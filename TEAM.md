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

- Phần việc đã làm: Cài đặt `.venv`/`.env`, tích hợp Gemini Live (`pyproject.toml`, `src/voice_agent/`), chạy thử baseline (CP1), thí nghiệm tuning ≥ 3 cấu hình & đo latency thực tế (CP4), test toàn bộ bộ câu hỏi bằng giọng nói và trích `logs/transcript-*.jsonl` (CP5), quay video demo 1–2 phút và hoàn thiện `report/README.md`.
- Commit / file chính: (điền mã commit và danh sách file đã sửa sau khi hoàn thành)
- Điều học được: (tự điền sau khi hoàn thành lab)

## VuDucAnh-2A202603573

- Phần việc đã làm:
  - Đã hoàn thành Knowledge Base **18 mục** cho domain *Hỗ trợ sinh viên / Quy chế học vụ* với câu trả lời thuần tiếng Việt, không markdown, dễ đọc TTS (`knowledge/faq.md`).
  - Đã hoàn thành bộ đánh giá **22 câu** gồm 18 câu trong phạm vi (văn nói, đồng nghĩa, không dấu) và 4 câu ngoài phạm vi (`"expect": null`), đạt `Retrieval accuracy: 100% (22/22)` khi chạy `voice-agent eval` (`eval/questions.json`).
  - Đã hoàn thiện `ARCHITECTURE.md` phần Mục 1 (System overview, sơ đồ pipeline Gemini Live Speech-to-Speech và bảng so sánh Bài nâng cao E vs cascade), Mục 3 (Grounding & an toàn) và Mục 5 (Failure policy); chuẩn bị sẵn Mục 2 & Mục 4 cho phần đo thực nghiệm.
  - Đã điền kết quả offline thật vào Mục 1 của `docs/EVALUATION.md` (`Retrieval accuracy: 100% (22/22)`) và dựng sẵn khung Mục 2–4 (22 câu hỏi và cấu trúc phân tích lỗi / đối chiếu Bài E).
  - Đang chờ đồng bộ với Khải: (1) pull code tích hợp Gemini Live (Mốc đồng bộ 1) để viết unit tests offline trong `tests/`, và (2) nhận `logs/transcript-*.jsonl` từ phiên test giọng nói CP5 để điền kết quả thực tế và phân tích 3 lỗi tiêu biểu vào `docs/EVALUATION.md`.
- Commit / file chính: `knowledge/faq.md`, `eval/questions.json`, `ARCHITECTURE.md`, `docs/EVALUATION.md`, `TEAM.md` (điền mã commit sau khi commit và push)
- Điều học được: Cách thiết kế Knowledge Base tối ưu cho TTS tiếng Việt và cơ chế so khớp unigram/bigram có IDF không dấu, đồng thời tách biệt rạch ròi giữa kiểm thử retrieval offline và đánh giá giọng nói end-to-end trung thực theo số liệu đo thật.
