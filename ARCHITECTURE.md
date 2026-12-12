# Voice Agent Architecture Record

Team cập nhật tài liệu này cùng source. Ghi quyết định kiểm chứng được (số liệu, file, lệnh),
không ghi API key. `voice-agent submission-check` fail nếu còn chữ `TODO`.

> 👀 Xem bài mẫu đã điền đầy đủ, có sơ đồ và biểu đồ: [`ARCHITECTURE.example.md`](docs/examples/ARCHITECTURE.example.md)

## 1. System overview

- **Domain đã chọn:** **Hỗ trợ sinh viên / Quy chế học vụ** (thuần tiếng Việt).
- **Người dùng mục tiêu:** sinh viên đại học cần tra cứu nhanh quy định học vụ và thủ tục hành chính bằng giọng nói qua trình duyệt (`http://localhost:7860/client`).
- **Phạm vi câu hỏi được trả lời:** 18 chủ đề trong `knowledge/faq.md` gồm đăng ký tín chỉ, rút học phần, bảo lưu và nghỉ học tạm thời, điều kiện dự thi, xin hoãn thi, phúc khảo bài thi, học bổng khuyến khích học tập, cảnh báo học vụ và buộc thôi học, miễn giảm học phí, khóa luận tốt nghiệp, thực tập doanh nghiệp, cách tính GPA và xếp loại tốt nghiệp, học lại và học cải thiện điểm, chuẩn đầu ra ngoại ngữ, xin giấy xác nhận sinh viên và bảng điểm, đóng học phí, cấp lại thẻ sinh viên, chuyển ngành và học song ngành.
- **Ngoài phạm vi:** thông tin đời sống (giá vàng, thời tiết, thể thao), ký túc xá, tuyển sinh hoặc dữ liệu cá nhân riêng của từng sinh viên → agent từ chối lịch sự theo mẫu chuẩn và gợi ý liên hệ Phòng Đào tạo hoặc Phòng Công tác Sinh viên.

### Sơ đồ luồng xử lý (Bài nâng cao E — Gemini Live Speech-to-Speech)

Nhóm lựa chọn phương án **Bài nâng cao E** với chế độ `PIPELINE_MODE=gemini-live` sử dụng `GeminiLiveLLMService` (Speech-to-Speech) chỉ cần duy nhất `GEMINI_API_KEY`, đồng thời giữ nguyên nhánh mặc định `PIPELINE_MODE=cascade` (`STT -> LLM -> TTS`) trong `src/voice_agent/bot.py` và `src/voice_agent/services.py` để bảo toàn unit test và CI hiện có.

```mermaid
flowchart LR
    MIC(["🎙️ Sinh viên nói"]) --> TIN["transport.input() (WebRTC)"]
    TIN --> UAGG["user_aggregator<br/>Silero VAD local (server VAD tắt)"]
    UAGG --> GLIVE["GeminiLiveLLMService<br/>Speech-to-Speech"]
    GLIVE <-->|"tool: search_knowledge"| KB[("📚 knowledge/faq.md<br/>18 mục quy chế học vụ")]
    GLIVE --> TOUT["transport.output() (WebRTC)"]
    TOUT --> SPK(["🔊 Sinh viên nghe"])
    GLIVE -.->|"chỉ báo nối tiếp"| AAGG["assistant_aggregator"]
    UAGG -.->|"on_user_turn_message_added"| LOG[("📝 logs/transcript-*.jsonl")]
    AAGG -.->|"on_assistant_turn_stopped"| LOG

    classDef io fill:#e3f2fd,stroke:#1e88e5,color:#0d47a1
    classDef ai fill:#ede7f6,stroke:#5e35b1,color:#311b92
    classDef data fill:#fff8e1,stroke:#f9a825,color:#5d4037
    class MIC,SPK,TIN,TOUT io
    class UAGG,GLIVE,AAGG ai
    class KB,LOG data
```

- **Thứ tự pipeline trong `src/voice_agent/bot.py` (`PIPELINE_MODE=gemini-live`):** `transport.input() -> user_aggregator -> llm (GeminiLiveLLMService) -> transport.output() -> assistant_aggregator`.
- **Turn-taking (`src/voice_agent/services.py`, `build_gemini_live`):** Tắt VAD phía server của Gemini (`GeminiVADParams(disabled=True)`) để Silero VAD chạy local (`VAD_STOP_SECS`, `VAD_CONFIDENCE`) và `ALLOW_INTERRUPTIONS` tiếp tục điều khiển ngắt lượt, phục vụ tuning CP4 nhất quán.
- **Điều chỉnh cho chế độ realtime (`src/voice_agent/bot.py`):** Lời chào khi client sẵn sàng kích hoạt qua `LLMRunFrame` (không đi qua `TTSSpeakFrame` vì không có bước TTS tách riêng); ghi transcript phía người dùng dùng sự kiện `on_user_turn_message_added` thay cho `on_user_turn_stopped` (vì Pipecat realtime phát `content=None` ở `on_user_turn_stopped`).

### So sánh kiến trúc: Gemini Live (Speech-to-Speech) vs Pipeline Cascade (Bài nâng cao E)

| Tiêu chí | Gemini Live (`GeminiLiveLLMService`, Bài E) | Pipeline Cascade (`STT → LLM → TTS`, nhánh nền) |
| --- | --- | --- |
| Số bước xử lý | 1 mô hình đa phương thức nhận âm thanh trực tiếp và xuất giọng nói trực tiếp | 3 chặng nối tiếp (`build_stt` → `build_llm` → `build_tts`) |
| Độ trễ lý thuyết | Tránh tích lũy độ trễ qua chặng văn bản trung gian giữa STT và TTS | Cộng dồn thời gian chờ VAD, STT, TTFB của LLM và TTFB của TTS |
| API key & tích hợp | Chỉ cần duy nhất Gemini API key | Cần OpenAI API key hoặc nhiều provider key riêng (`openai`, `anthropic`, `deepgram`, `cartesia`) |
| Chất lượng tiếng Việt | Phát âm và ngữ điệu hội thoại liền mạch trực tiếp từ mô hình Live | Phụ thuộc riêng từng cặp STT nhận dạng và TTS tổng hợp |
| Grounding & Tool calling | Dùng chung tool `search_knowledge`, `KnowledgeBase` và system prompt trong `prompts.py` | Dùng chung tool `search_knowledge`, `KnowledgeBase` và system prompt trong `prompts.py` |
| Khả năng debug | Khó cô lập lỗi nghe vs lỗi nói nếu chưa có transcript trung gian chi tiết | Dễ tách biệt lỗi tại từng chặng qua log STT, output text LLM và audio TTS |
| Chi phí & vận hành | Quản lý tập trung qua một kết nối realtime duy nhất | Quản lý riêng tham số và đơn giá từng dịch vụ STT/LLM/TTS |

*Lưu ý trung thực dữ liệu:* Phần so sánh trên mô tả khác biệt kiến trúc. Mọi số liệu latency, TTFB và độ chính xác thực tế trong báo cáo chỉ dùng kết quả đo thật từ phiên chạy Gemini Live (không bịa số đo live của pipeline cascade).

## 2. Thành phần và cấu hình chốt

| Thành phần | Provider / model | Tham số chính | Lý do chọn |
| --- | --- | --- | --- |
| Gemini Live (Speech-to-Speech) | Google `GeminiLiveLLMService` (`PIPELINE_MODE=gemini-live`, model `models/gemini-3.8-live`) | `language=vi-VN`, `GeminiVADParams(disabled=True)`, `TTS_VOICE=Charon`, `LLM_TEMPERATURE=0.3`, `LLM_MAX_TOKENS=300` | Chạy trọn vẹn nghe-hiểu-nói chỉ với `GEMINI_API_KEY`, phản hồi tiếng Việt tự nhiên và gọi được `search_knowledge` |
| VAD / turn-taking | Silero VAD local (`build_vad`, tắt server VAD của Gemini) | `VAD_STOP_SECS=0.6`, `VAD_CONFIDENCE=0.7`, `ALLOW_INTERRUPTIONS=true` | Giảm nhạy tạp âm cuối câu so với mặc định `0.2s`, đồng thời vẫn giữ ngắt lời (barge-in) mượt |
| Knowledge base | `knowledge/faq.md` (18 mục quy chế học vụ) | `KB_TOP_K=3`, `KB_MIN_SCORE=0.2` | Câu trả lời 2–3 câu tiếng Việt rõ ràng, không markdown; đạt 100% (`22/22`) trên `voice-agent eval` offline |
| Cascade dự phòng (nhánh nền) | OpenAI / Anthropic / Deepgram / Cartesia (`src/voice_agent/services.py`) | Giữ nguyên cấu hình tương thích `config.py` | Bảo toàn unit test hiện có và giữ CI xanh song song với nhánh Bài E |

## 3. Grounding và an toàn

```mermaid
flowchart TD
    Q["Câu hỏi của sinh viên"] --> G{"Chào hỏi /<br/>cảm ơn / tạm biệt?"}
    G -->|có| R1["Trả lời tự nhiên<br/>không gọi tool"]
    G -->|không| S["Gọi search_knowledge(query)"]
    S --> F{"found == true?"}
    F -->|true| R2["Trả lời ≤ 3 câu ngắn<br/>chỉ bám theo results"]
    F -->|false| R3["'Xin lỗi, mình chưa có thông tin<br/>này trong tài liệu.' + gợi ý"]

    classDef ok fill:#e8f5e9,stroke:#43a047,color:#1b5e20
    classDef no fill:#ffebee,stroke:#e53935,color:#b71c1c
    classDef gate fill:#fff3e0,stroke:#fb8c00,color:#e65100
    class R1,R2 ok
    class R3 no
    class G,F gate
```

- **Quy tắc trong system prompt (`src/voice_agent/prompts.py`, `build_system_prompt`):**
  - Bắt buộc trả lời bằng tiếng Việt (`AGENT_LANGUAGE=vi`), không dùng markdown, emoji, ký hiệu đặc biệt, bảng hay gạch đầu dòng; giới hạn tối đa 3 câu ngắn trừ khi người dùng yêu cầu giải thích thêm.
  - Mọi câu hỏi về kiến thức đều phải gọi tool `search_knowledge` trước khi trả lời và chỉ sử dụng thông tin tool trả về, không bịa thông tin.
  - Câu chào hỏi, cảm ơn, tạm biệt được trả lời tự nhiên mà không cần gọi tool; câu hỏi mơ hồ hoặc nghe chưa rõ phải hỏi lại một câu ngắn để làm rõ.
- **Xử lý khi `found=false` và chặn bịa thông tin (`src/voice_agent/tools.py`, `src/voice_agent/knowledge.py`):**
  - `KnowledgeBase.search` chuẩn hóa chữ thường, thay `đ` thành `d`, bỏ dấu tiếng Việt, lọc `STOPWORDS`, so khớp unigram và bigram âm tiết theo trọng số IDF (`QUESTION_WEIGHT = 1.0`, `ANSWER_WEIGHT = 0.6`).
  - Khi câu truy vấn rỗng hoặc không có mục nào đạt ngưỡng `score >= KB_MIN_SCORE` (mặc định `0.2`), `search_knowledge` trả về `{"found": False, "results": []}` (không trả về nội dung để LLM suy diễn), và prompt bắt buộc trả lời theo câu mẫu `"Xin lỗi, mình chưa có thông tin này trong tài liệu."` kèm gợi ý chủ đề khác.
- **An toàn secret và dữ liệu log (`src/voice_agent/config.py`, `transcript.py`, `.gitignore`):**
  - File `.env` và `logs/*` bị chặn bởi `.gitignore` và được kiểm tra tự động qua `tests/test_release_safety.py` (bao gồm nhận diện mẫu `GEMINI_API_KEY` dạng `AIza...` cùng các key OpenAI/Anthropic/Deepgram) và `voice-agent submission-check`.
  - Trường `api_keys` trong `AgentConfig` dùng `repr=False`, và `mask_secret` che giá trị `GEMINI_API_KEY` (cũng như các provider key khác) khi in `cfg.summary()`.
  - `TranscriptLogger` chỉ ghi bản text từng lượt (`role`, `text`, các cờ như `interrupted`, `greeting`) qua `on_user_turn_message_added` (chế độ `gemini-live`) hoặc `on_user_turn_stopped` (chế độ `cascade`) cùng `on_assistant_turn_stopped` vào `logs/transcript-<session>.jsonl`; không lưu file ghi âm, không ghi API key, và các trích đoạn đưa vào tài liệu báo cáo phải xóa thông tin cá nhân nếu có.

## 4. Thí nghiệm tuning

Đo từ các phiên chạy thực tế trong `logs/transcript-*.jsonl`. Lưu ý: `ts` trong JSONL ghi thời điểm flush user message (lúc bot bắt đầu phản hồi ở realtime mode) và thời điểm kết thúc lượt nói của bot, nên giá trị `Δts` dưới đây là **thời gian hoàn tất một lượt trả lời** (không phải TTFB terminal, do log terminal không lưu ra file). Mỗi cấu hình hỏi cùng 5 câu (4 câu quy chế học vụ + 1 câu giá vàng ngoài phạm vi).

| # | Thay đổi so với baseline | Thời gian lượt TB `Δts` (s) | Số lần bị cắt lời | Đúng / tổng | Nhận xét |
| --- | --- | ---: | ---: | ---: | --- |
| 0 | Baseline Gemini Live (`VAD_STOP_SECS=0.2`, `LLM_TEMPERATURE=0.3`, `ALLOW_INTERRUPTIONS=true`) · phiên `9abf96b3` | 4.41 (5 câu chính) | 0 | 5 / 5 | Trả lời đúng 5/5 (có 1 lỗi STT `"Mỗi kỳ... tín chỉ"` → `"Mobi... tỉnh chỉ"` nhưng vẫn trả lời đúng), cuối phiên nhặt thêm 1 tạp âm `"la batterie"` do `0.2s` quá nhạy |
| 1 | `VAD_STOP_SECS=0.6` · phiên `5ad16685` | 4.50 | 0 | 5 / 5 | Sạch tạp âm cuối phiên, 5/5 câu đúng/từ chối chuẩn, vẫn giữ barge-in tự nhiên |
| 2 | `VAD_STOP_SECS=1.0`, `LLM_TEMPERATURE=0.1` · phiên `cfd2d0b7` | 4.68 (5 câu chính) | 1 | 5 / 5 | Đầu phiên bị tạp âm/echo kích hoạt cắt lời lúc chào (`interrupted=true`), chờ lượt lâu hơn ở vài câu |
| 3 | `VAD_STOP_SECS=0.6`, `ALLOW_INTERRUPTIONS=false` · phiên `1f984ef1` | 5.36 | 0 | 5 / 5 | Rất ổn định trước tiếng ồn nhưng người dùng không thể nói chen ngang khi bot đang đọc |

**Kết luận cấu hình chốt và trade-off:** Chọn **Cấu hình 1** (`VAD_STOP_SECS=0.6`, `LLM_TEMPERATURE=0.3`, `ALLOW_INTERRUPTIONS=true`, `TTS_VOICE=Charon`, `models/gemini-3.8-live`). Tăng `VAD_STOP_SECS` từ `0.2s` lên `0.6s` loại bỏ được kích hoạt giả từ tạp âm ngắn mà gần như không làm tăng thời gian phản hồi, trong khi giữ `ALLOW_INTERRUPTIONS=true` bảo toàn khả năng ngắt lời bắt buộc của voice agent (khác với `false` ở Cấu hình 3).

## 5. Failure policy

| Tình huống | Hành vi mong muốn | Đã kiểm tra? |
| --- | --- | --- |
| Câu hỏi ngoài tài liệu | `search_knowledge` trả về `found=false`; bot từ chối lịch sự bằng câu mẫu chuẩn và gợi ý chủ đề quy chế học vụ khác hoặc liên hệ Phòng Đào tạo / Phòng Công tác Sinh viên | Offline eval: đã kiểm tra 4/4; giọng nói live: đã kiểm tra ở các phiên `9abf96b3`, `5ad16685`, `cfd2d0b7`, `1f984ef1` (giá vàng) và `9576f074` (bóng đá, ký túc xá) — từ chối đúng 100% |
| STT nghe sai / câu mơ hồ | Không đoán mò; hỏi lại một câu ngắn để người dùng xác nhận hoặc nói rõ lại ý cần tra cứu | Đã quan sát ở phiên live: câu ngắn mơ hồ (`"Anh ơi."` ở `8f83b865`) bot hỏi lại ngắn gọn; lỗi nghe nhầm âm tiết nhẹ (`"tốn"` → `"tối thiểu"`, `"khuyến khích"` → `"Quy tắc"`) vẫn tra đúng nhờ giữ ngữ cảnh và so khớp từ khóa |
| Người dùng ngắt lời (barge-in) | Khi `ALLOW_INTERRUPTIONS=true`, bot dừng phát âm thanh ngay và lắng nghe lượt nói mới; khi `false`, áp dụng `AlwaysUserMuteStrategy` trong `src/voice_agent/bot.py` | Đã kiểm tra `ALLOW_INTERRUPTIONS=true` (dừng ngay khi có tín hiệu nói chen, ghi nhận `"interrupted": true` trong `8f83b865` và `cfd2d0b7`) và `ALLOW_INTERRUPTIONS=false` ở phiên `1f984ef1` (0 lần ngắt) |
| Provider lỗi 401/429/timeout | `voice-agent check --online` kiểm tra API key trước khi chạy (bao gồm provider `gemini` qua `generativelanguage.googleapis.com/v1beta/models` với header `x-goog-api-key`) và báo lỗi HTTP rõ ràng (`key bị từ chối`, `hết quota`, `không kết nối được`) | Offline unit test (`tests/test_cli_robustness.py`): đã kiểm tra 200/401/429/ConnectError; kiểm tra live online: đã chạy `voice-agent check --online` trả `✓ gemini: key hợp lệ` |
| Người dùng im lặng lâu | `SileroVADAnalyzer` giữ trạng thái chờ cho tới khi phát hiện giọng nói đủ `VAD_CONFIDENCE` và im lặng đủ `VAD_STOP_SECS`, không tự ý phát biểu | Đã kiểm tra trong phiên `9576f074` (khoảng nghỉ ~28 giây từ lúc chào đến câu hỏi đầu tiên, bot không tự phát ngôn ngoài lượt) |

## 6. Reproducibility

- **Môi trường đã đo:** Windows PowerShell, Python `3.12.16` (`.venv`), `pipecat-ai==1.18.0`, `google-genai==3.9.0`.
- **Model & tham số chốt:** `PIPELINE_MODE=gemini-live`, `LLM_MODEL=models/gemini-3.8-live`, `TTS_VOICE=Charon`, `AGENT_LANGUAGE=vi`, `LLM_TEMPERATURE=0.3`, `LLM_MAX_TOKENS=300`, `KB_TOP_K=3`, `KB_MIN_SCORE=0.2`, `VAD_STOP_SECS=0.6`, `VAD_CONFIDENCE=0.7`, `ALLOW_INTERRUPTIONS=true`.
- **Lệnh cài đặt và chạy lại:**
  ```powershell
  uv pip install -e ".[dev]" --python .\.venv\Scripts\python.exe
  .\.venv\Scripts\Activate.ps1
  voice-agent check --online
  voice-agent eval
  voice-agent run   # mở http://localhost:7860/client
  ```
- **Lưu ý thực nghiệm:** Chạy WebRTC cục bộ trên `localhost:7860/client` với micro/tai nghe trong phòng yên tĩnh; 5 phiên log thực nghiệm được lưu cục bộ tại `logs/transcript-{9abf96b3,5ad16685,cfd2d0b7,1f984ef1,9576f074}.jsonl` (không commit lên Git theo `.gitignore`).
