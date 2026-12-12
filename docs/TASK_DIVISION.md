# Kế hoạch thực hiện & Phân công công việc — Day 26 Voice Agent

- **Nhóm:** Tomato (`K5-L3A-Track3-Day26-Tomato-VoiceAgent`)
- **Lớp:** L3A
- **Thành viên:**
  1. **Nguyễn Viết Mạnh Khải** (`2A202603664`) — Trưởng nhóm
  2. **Vũ Đức Anh** (`2A202603573`) — Thành viên
- **Thời lượng chuẩn:** 4 giờ (240 phút), nộp trước **23h59 ngày làm lab (GMT+7)**.

---

## 1. Tóm tắt bài lab & Phương án kỹ thuật đã chốt

### Mục tiêu bài lab
Xây dựng **voice agent hỏi đáp bằng tiếng Việt** chạy thời gian thực trên trình duyệt (`http://localhost:7860/client` qua WebRTC, framework **Pipecat**):
- Nghe người dùng nói, hiểu câu hỏi, trả lời bằng giọng nói.
- Chỉ trả lời dựa trên tài liệu trong `knowledge/faq.md` thông qua tool `search_knowledge` (`src/voice_agent/tools.py`) — không bịa thông tin.
- Từ chối lịch sự khi câu hỏi nằm ngoài tài liệu (`expect: null` trong eval).
- Hỗ trợ ngắt lời (barge-in) và cấu hình qua `.env`.

### Phương án của nhóm Tomato
- **Domain:** **Hỗ trợ sinh viên / Quy chế học vụ** (thuần tiếng Việt, câu hỏi và câu trả lời rành mạch, thuận lợi cho nhận dạng giọng nói và tìm kiếm từ khóa trong `src/voice_agent/knowledge.py`).
- **API key & Kiến trúc:** Chỉ dùng **duy nhất Gemini API key**, thực hiện **Bài nâng cao E — Speech-to-speech (`GeminiLiveLLMService`)** trong `docs/advanced/README.md` (thay cho pipeline cascade STT → LLM → TTS vốn mặc định yêu cầu key OpenAI/Deepgram/Cartesia trong `src/voice_agent/config.py` và `src/voice_agent/services.py`).
  - Vẫn giữ tool `search_knowledge` và ghi transcript vào `logs/transcript-*.jsonl`.
  - Mở rộng song song (bổ sung `google` extra vào `pyproject.toml` và nhánh Gemini Live trong `config.py`, `services.py`, `bot.py`, `cli.py`) thay vì xóa code cascade cũ, để không làm hỏng các unit test hiện có (`tests/test_config.py`, `tests/test_pipeline.py`) và giữ CI (`.github/workflows/quality.yml`) xanh.
  - Bài E đã đủ mức tối đa **+10 điểm bonus** (theo `RUBRIC.md`, làm nhiều bài nâng cao cũng tối đa +10đ và tổng điểm tối đa 100đ), nên không làm thêm Bài C để giữ phạm vi gọn trong 4 giờ.
- **Điều kiện làm việc thực tế:**
  - **Khải** phụ trách chạy live `voice-agent run`, giữ Gemini API key trong `.env`, test giọng nói trực tiếp, đo latency, tuning và quay video demo.
  - **Đức Anh** phụ trách toàn bộ phần offline: thiết kế Knowledge Base (`knowledge/faq.md`), bộ đánh giá (`eval/questions.json`), viết unit tests mới cho Gemini Live (`tests/`), và soạn/phân tích tài liệu (`ARCHITECTURE.md`, `docs/EVALUATION.md`).

---

## 2. Thang điểm & Điều kiện vượt qua `submission-check`

### Bảng điểm (`RUBRIC.md`)
| Tiêu chí | Điểm | Bằng chứng người chấm xem |
| --- | ---: | --- |
| Agent chạy end-to-end, demo đủ 3 tình huống (trả lời đúng, từ chối, ngắt lời) | 25 | Video Google Drive trong `report/README.md` |
| Grounding: trả lời đúng tài liệu, từ chối ngoài phạm vi, không bịa | 25 | `docs/EVALUATION.md`, `eval/questions.json`, `knowledge/faq.md` |
| Tuning có số liệu: ≥ 3 cấu hình, latency đo thực tế, kết luận có lý do | 20 | `ARCHITECTURE.md` mục 4 |
| `ARCHITECTURE.md` + `docs/EVALUATION.md` đầy đủ, khớp với code | 15 | `ARCHITECTURE.md`, `docs/EVALUATION.md` |
| Chất lượng repo: test/CI xanh, không lộ secret, commit rõ ràng | 15 | GitHub Actions, lịch sử commit |
| **Bonus (Bài E: Gemini Live)** | **+10** | Code + test mới + cập nhật `ARCHITECTURE.md` & `docs/EVALUATION.md` (tổng điểm tối đa 100) |

### Ngưỡng tự động của `voice-agent submission-check` (`src/voice_agent/cli.py`)
- `ARCHITECTURE.md` và `docs/EVALUATION.md` không còn chữ `TODO` (ngoài backtick).
- `report/README.md` có link Google Drive dạng `https://drive.google.com/file/d/...` hoặc `https://drive.google.com/open?id=...`.
- `knowledge/faq.md` có **≥ 15 mục** (`## Câu hỏi`).
- `eval/questions.json` có **≥ 15 câu**, trong đó **≥ 3 câu** ngoài phạm vi (`"expect": null`).
- `voice-agent eval` đạt **≥ 80%**.
- Không commit `.env` (`git ls-files .env` phải rỗng).

---

## 3. Phân công chi tiết theo lộ trình 4 giờ

| Khung giờ | Nguyễn Viết Mạnh Khải (`2A202603664` — Trưởng nhóm) | Vũ Đức Anh (`2A202603573` — Thành viên) |
| --- | --- | --- |
| **0:00 – 1:15** | **Setup & Code Gemini Live (CP1 + Bài E)**<br>- Tạo `.venv` (`py -3 -m venv .venv`), cài `pip install -e ".[dev]"`, tạo `.env` từ `.env.example` với Gemini API key.<br>- Thêm `google` extra vào `pyproject.toml`.<br>- Tích hợp Gemini Live (`config.py`, `services.py`, `bot.py`, `cli.py` cho `check --online`), giữ nguyên nhánh cũ.<br>- Chạy `voice-agent run` trên `http://localhost:7860/client`, kiểm tra nghe/nói tiếng Việt, gọi `search_knowledge` và ngắt lời.<br>- Commit & push code Gemini Live lên repo. | **Knowledge Base & Bộ Eval (CP2 + CP3, song song)**<br>- Thiết kế `knowledge/faq.md` với **≥ 15 mục** domain *Hỗ trợ sinh viên / Quy chế học vụ* (đăng ký tín chỉ, rút học phần, bảo lưu, điều kiện dự thi, phúc khảo, học bổng, cảnh báo học vụ, miễn giảm học phí, khóa luận, thực tập...).<br>- Viết mỗi mục 1 ý, 1–3 câu dễ đọc thành tiếng, không bảng/ký hiệu rườm rà; heading chứa từ khóa người nói hay dùng.<br>- Viết `eval/questions.json` **≥ 15 câu** (≥ 3 câu `"expect": null`), dùng văn nói/đồng nghĩa/không dấu.<br>- Chạy `voice-agent ask` và `voice-agent eval` đạt **≥ 80%** (mục tiêu ≥ 90%), push lên repo. |
| **1:15 – 1:40** | **Mốc đồng bộ 1:** Pull `knowledge/faq.md` + `eval/questions.json` của Đức Anh; kiểm tra chạy live Gemini Live với KB mới và chỉnh `AGENT_NAME`, `AGENT_PERSONA`, `AGENT_GREETING` trong `.env`. | **Mốc đồng bộ 1:** Pull code Gemini Live của Khải về để chuẩn bị viết unit tests offline. |
| **1:40 – 2:45** | **Tuning thực nghiệm (CP4)**<br>- Thử **≥ 3 cấu hình** Gemini Live (mỗi cấu hình hỏi cùng ≥ 5 câu), đổi từng tham số: `VAD_STOP_SECS` (`0.2` / `0.6` / `1.0`), giọng đọc / `LLM_TEMPERATURE` / `KB_MIN_SCORE`, `ALLOW_INTERRUPTIONS`.<br>- Ghi lại latency thực tế (TTFB trong log / bấm giờ), số lần cắt lời, độ chính xác câu trả lời và kết luận cấu hình chốt. | **Unit tests mới & Khung `ARCHITECTURE.md`**<br>- Viết unit tests cho Gemini Live trong `tests/test_config.py` và `tests/test_pipeline.py` (dùng key giả, test offline, không phá test cascade cũ).<br>- Chạy `ruff check . && pytest -q` đảm bảo xanh.<br>- Viết mục 1 (sơ đồ pipeline Gemini Live), mục 3 (grounding & an toàn), mục 5 (failure policy) và phần so sánh kiến trúc Gemini Live vs cascade cho Bài E trong `ARCHITECTURE.md`. |
| **2:45 – 3:15** | **Test giọng nói E2E & Quay video demo (CP5)**<br>- Dùng cấu hình chốt hỏi bằng giọng nói toàn bộ ≥ 15 câu trong `eval/questions.json`.<br>- Trích dữ liệu câu nói / STT / trả lời / TTFB từ `logs/transcript-*.jsonl` (đã xóa thông tin nhạy cảm nếu có) gửi Đức Anh.<br>- Quay video màn hình có tiếng dài **1–2 phút** đủ 3 tình huống: (1) trả lời đúng từ KB, (2) từ chối ngoài phạm vi, (3) ngắt lời bot. | **Chuẩn bị khung `docs/EVALUATION.md`**<br>- Chạy và dán kết quả dòng cuối của `voice-agent eval` vào mục 1 của `docs/EVALUATION.md`.<br>- Chuẩn bị sẵn bảng kết quả mục 2, bảng tổng hợp mục 3 và khung phân tích 3 lỗi mục 4 để điền ngay khi nhận log từ Khải. |
| **3:15 – 4:00** | **Hoàn thiện & Chốt nộp bài**<br>- Điền số liệu thực tế vào mục 2, 4, 6 của `ARCHITECTURE.md`.<br>- Upload video lên Google Drive (quyền *Bất kỳ ai có đường liên kết đều xem được*), dán link + khai báo sử dụng AI vào `report/README.md`.<br>- Cập nhật mục `NguyenVietManhKhai-2A202603664` trong `TEAM.md`.<br>- Chạy `ruff check . && pytest -q` và `voice-agent submission-check`, kiểm tra CI xanh trên GitHub. | **Phân tích kết quả & Rà soát cuối**<br>- Điền đầy đủ bảng kết quả giọng nói, tổng hợp chỉ số và phân tích 3 lỗi tiêu biểu trong `docs/EVALUATION.md`.<br>- Ghi rõ phần đối chiếu Bài E (chỉ dùng số liệu đo thật trên Gemini Live, không bịa số đo live của cascade).<br>- Cập nhật mục `VuDucAnh-2A202603573` trong `TEAM.md`, kiểm tra không còn `TODO` trong tài liệu. |

---

## 4. Quy tắc phối hợp & Checklist trước khi nộp LMS

1. **Bảo mật (`RULES.md`):**
   - Tuyệt đối **không** commit `.env`, API key, file ghi âm hoặc file video lên Git.
   - Không đưa dữ liệu cá nhân trong `logs/transcript-*.jsonl` vào tài liệu nộp.
2. **Trung thực số liệu (`RULES.md`):**
   - Mọi số liệu latency, transcript, tỷ lệ đúng/từ chối phải lấy từ lần chạy thực tế.
   - Khai báo đầy đủ các công cụ AI đã sử dụng trong `report/README.md`.
3. **Checklist cuối cùng (`SUBMISSION.md`):**
   - [ ] `ruff check . && pytest -q` pass toàn bộ.
   - [ ] `voice-agent submission-check` báo `Sẵn sàng nộp bài.`
   - [ ] Tab **Actions** trên GitHub màu xanh.
   - [ ] Link video Google Drive trong `report/README.md` mở được bằng cửa sổ ẩn danh và có tiếng.
   - [ ] `TEAM.md`, `ARCHITECTURE.md`, `docs/EVALUATION.md`, `report/README.md` đã hoàn thiện đầy đủ.
   - [ ] **Cả Nguyễn Viết Mạnh Khải và Vũ Đức Anh** đều tự nộp link repo `https://github.com/manhkhai205/K5-L3A-Track3-Day26-Tomato-VoiceAgent` lên LMS trước **23h59 GMT+7**.
