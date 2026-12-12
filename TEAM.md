# Thông tin nhóm

Chỉ điền file này nếu **làm nhóm (2–3 người)**. Làm cá nhân thì không cần điền.

Tên nhóm: Tomato
Lớp (L3A / L3B): L3A

## Thành viên

| STT | Họ tên | MSSV | Vai trò | Phần việc chính |
| --- | --- | --- | --- | --- |
| 1 | Nguyễn Viết Mạnh Khải | 2A202603664 | Trưởng nhóm | Cài đặt môi trường, tích hợp Gemini Live (Bài nâng cao E), chạy baseline & tuning ≥ 3 cấu hình (CP1, CP4), test giọng nói & quay video demo (CP5), `report/README.md` & `submission-check` |
| 2 | Vũ Đức Anh | 2A202603573 | Thành viên | Thiết kế Knowledge Base domain Hỗ trợ sinh viên / Quy chế học vụ (`knowledge/faq.md`), bộ đánh giá (`eval/questions.json`), viết unit tests mới cho Gemini Live (`tests/`), soạn & phân tích `ARCHITECTURE.md` và `docs/EVALUATION.md` |

## Phần cá nhân

Mỗi thành viên tự cập nhật lại danh sách commit / file chính và điều học được sau khi hoàn thành phần việc của mình.

## NguyenVietManhKhai-2A202603664

- Phần việc đã làm:
  - Cài đặt `.venv`/`uv`, cấu hình `.env` với `GEMINI_API_KEY` và tích hợp chế độ `PIPELINE_MODE=gemini-live` (Bài nâng cao E: `pyproject.toml`, `src/voice_agent/config.py`, `services.py`, `bot.py`, `cli.py`, `.env.example`).
  - Lập kế hoạch chia việc nhóm (`docs/TASK_DIVISION.md`, `TEAM.md`).
  - Thực hiện chạy thử live (CP1: `8f83b865`), thí nghiệm tuning 4 cấu hình trên Gemini Live (CP4: `9abf96b3`, `5ad16685`, `cfd2d0b7`, `1f984ef1`), test giọng nói trên KB Quy chế học vụ (`9576f074`), hoàn thiện `ARCHITECTURE.md`, `docs/EVALUATION.md`, quay video demo và nộp `report/README.md`.
- Commit / file chính: `874504b` (`TEAM.md`, `docs/TASK_DIVISION.md`), `a611639` (`pyproject.toml`, `.env.example`, `src/voice_agent/config.py`, `services.py`, `bot.py`, `cli.py`), cùng commit hoàn thiện báo cáo cuối (`ARCHITECTURE.md`, `docs/EVALUATION.md`, `report/README.md`, `TEAM.md`).
- Điều học được: Cách tích hợp pipeline speech-to-speech (`GeminiLiveLLMService`) giữ tool calling grounding với Silero VAD local, đánh đổi giữa `VAD_STOP_SECS` (chống tạp âm vs độ nhạy) và `ALLOW_INTERRUPTIONS` (ngắt lời tự nhiên vs ổn định), và tầm quan trọng của việc đối chiếu log thực tế để phát hiện lỗi nhận dạng giọng nói.

## VuDucAnh-2A202603573

- Phần việc đã làm:
  - Đã hoàn thành Knowledge Base **18 mục** cho domain *Hỗ trợ sinh viên / Quy chế học vụ* với câu trả lời thuần tiếng Việt, không markdown, dễ đọc TTS (`knowledge/faq.md`).
  - Đã hoàn thành bộ đánh giá **22 câu** gồm 18 câu trong phạm vi (văn nói, đồng nghĩa, không dấu) và 4 câu ngoài phạm vi (`"expect": null`), đạt `Retrieval accuracy: 100% (22/22)` khi chạy `voice-agent eval` (`eval/questions.json`).
  - Đã đồng bộ theo commit `a611639` để bổ sung bộ unit tests cho chế độ Gemini Live: kiểm tra cấu hình & che key (`tests/test_config.py`), factory `build_gemini_live` & đăng ký tool `search_knowledge` (`tests/test_pipeline.py`), kiểm tra `ping_provider("gemini")` (`tests/test_cli_robustness.py`), và quét lộ `GEMINI_API_KEY` (`tests/test_release_safety.py`).
  - Đã cập nhật `ARCHITECTURE.md` khớp hoàn toàn với kiến trúc thực tế của commit `a611639` (Mục 1, bảng so sánh Bài nâng cao E vs cascade, mặc định Mục 2, Mục 3 Grounding & an toàn, Mục 5 Failure policy) và giữ `TODO` ở các ô đo thực nghiệm của Khải.
  - Đã điền kết quả offline thật vào Mục 1 của `docs/EVALUATION.md` (`Retrieval accuracy: 100% (22/22)`) và dựng sẵn khung Mục 2–4 (22 câu hỏi và cấu trúc phân tích lỗi / đối chiếu Bài E).
  - Đã hoàn thành toàn bộ phần việc offline; phần đo giọng nói cuối cùng (`docs/EVALUATION.md` mục 2–4) do Khải trực tiếp tổng hợp từ log chạy thật để kịp nộp bài.
- Commit / file chính: `962e110` (`knowledge/faq.md`, `eval/questions.json`, `ARCHITECTURE.md`, `docs/EVALUATION.md`, `TEAM.md`), `bba2ee0` (`tests/test_config.py`, `tests/test_pipeline.py`, `tests/test_cli_robustness.py`, `tests/test_release_safety.py`, `ARCHITECTURE.md`, `TEAM.md`)
- Điều học được: Cách thiết kế Knowledge Base tối ưu cho TTS tiếng Việt và cơ chế so khớp unigram/bigram có IDF không dấu, cách viết unit test offline cho pipeline Speech-to-Speech và kiểm thử mock HTTP không cần key thật, đồng thời tách biệt rạch ròi giữa kiểm thử offline và đánh giá giọng nói end-to-end trung thực theo số liệu đo thật.
