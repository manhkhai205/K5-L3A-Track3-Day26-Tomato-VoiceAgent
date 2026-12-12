# Đánh giá end-to-end

Hỏi bằng **giọng nói** toàn bộ câu trong `eval/questions.json` (cấu hình chốt trong
`ARCHITECTURE.md`). Lấy câu người dùng nói (transcript) và câu bot trả lời từ `logs/transcript-*.jsonl`.

> 👀 Xem bài mẫu đã điền đầy đủ, có sơ đồ và biểu đồ: [`EVALUATION.example.md`](examples/EVALUATION.example.md)

## 1. Retrieval offline

```bash
voice-agent eval
```

```text
Retrieval accuracy: 100% (22/22)
```

- 18/18 câu hỏi trong phạm vi (`knowledge/faq.md`, gồm câu dùng văn nói, từ đồng nghĩa và không dấu) khớp đúng heading mục tiêu.
- 4/4 câu hỏi ngoài phạm vi (`"expect": null`) đều có điểm dưới `KB_MIN_SCORE=0.2` nên trả về `None` (`found=false`).

## 2. Kết quả bằng giọng nói

Ký hiệu sử dụng: ✅ đúng tài liệu · ⚠️ đúng một phần · ❌ sai · 🚫 từ chối đúng · ⏸️ chưa hỏi live trong phiên cuối (đã đạt offline eval `100%`).

Các câu trả lời live được tổng hợp trực tiếp từ phiên E2E chính (`logs/transcript-9576f074.jsonl`) và các câu bổ sung đã hỏi live ở phiên tuning cấu hình chốt (`logs/transcript-5ad16685.jsonl`).

| # | Câu hỏi (nói) | STT nghe được / Transcript user | Bot trả lời (tóm tắt) | Đúng tài liệu? | Ghi chú |
| --- | --- | --- | --- | --- | --- |
| 1 | mỗi kỳ được đăng ký tối đa mấy tín chỉ | `Mỗi kỳ được đăng ký tối đa mấy tín chỉ?` | Học kỳ chính tối đa 24 tín chỉ; có thể xin điều chỉnh nếu kỳ cuối hoặc GPA cao | ✅ | Phiên `9576f074` (`Δts=6.45s`) |
| 2 | muốn rút môn học để không bị tính điểm thì hạn chót là lúc nào | `muốn rút môn học để không bị tính điểm. Thì hạn chót là lúc nào?` | Trong 4 tuần đầu kỳ chính hoặc 2 tuần đầu kỳ phụ, nộp đơn trực tuyến | ✅ | Phiên `9576f074` (`Δts=5.56s`) |
| 3 | thu tuc bao luu ket qua hoc tap | `thủ tục bảo lưu kết quả học tập` | Nộp đơn xin nghỉ học tạm thời, minh chứng hợp lệ và xác nhận khoa về Phòng Đào tạo | ✅ | Phiên `9576f074` (`Δts=4.09s`) |
| 4 | cần đi học bao nhiêu phần trăm số buổi mới được đi thi | Chưa hỏi live trong phiên cuối | Đã kiểm tra retrieval offline (`0.24 >= 0.2`) | ⏸️ | Chưa hỏi live |
| 5 | em bị ốm đúng hôm thi cuối kỳ thì xin hoãn thi thế nào | Chưa hỏi live trong phiên cuối | Đã kiểm tra retrieval offline (`0.50 >= 0.2`) | ⏸️ | Chưa hỏi live |
| 6 | làm sao để xin phúc khảo bài thi nếu thấy điểm chưa đúng | Chưa hỏi live trong phiên cuối | Đã kiểm tra retrieval offline (`0.42 >= 0.2`) | ⏸️ | Chưa hỏi live |
| 7 | dieu kien xet hoc bong khuyen khich hoc tap | `điều kiện xét học bổng Quy tắc học tập là gì?` | Đăng ký tối thiểu 15 tín chỉ, không có môn dưới trung bình hoặc điểm F trong kỳ xét | ✅ | Phiên `5ad16685` (`Δts=3.56s`); nghe nhầm nhẹ `"khuyến khích"` → `"Quy tắc"` nhưng trả lời đúng |
| 8 | bị cảnh báo học vụ mấy lần thì bị buộc thôi học | `bị cảnh báo học vụ Mấy lần thì bị đuổi học?` | Bị buộc thôi học nếu cảnh báo học vụ 2 lần liên tiếp hoặc quá thời gian đào tạo tối đa | ✅ | Phiên `9576f074` (`Δts=3.48s`) |
| 9 | sinh viên thuộc diện chính sách cần giấy tờ gì để miễn giảm học phí | Chưa hỏi live trong phiên cuối | Đã kiểm tra retrieval offline (`0.60 >= 0.2`) | ⏸️ | Chưa hỏi live |
| 10 | muốn làm khóa luận tốt nghiệp thì cần đạt điểm trung bình mấy chấm | Chưa hỏi live trong phiên cuối | Đã kiểm tra retrieval offline (`0.39 >= 0.2`) | ⏸️ | Chưa hỏi live |
| 11 | đi thực tập doanh nghiệp bao nhiêu tuần và nộp báo cáo sao | Chưa hỏi live trong phiên cuối | Đã kiểm tra retrieval offline (`0.65 >= 0.2`) | ⏸️ | Chưa hỏi live |
| 12 | xep loai tot nghiep va cach tinh GPA | `xếp loại tốt nghiệp và cách tính GPA` | Thang điểm 4: tổng tích số điểm quy đổi và tín chỉ chia tổng số tín chỉ | ✅ | Phiên `9576f074` (`Δts=3.79s`) |
| 13 | môn bị điểm D có được đăng ký học cải thiện điểm không | Chưa hỏi live trong phiên cuối | Đã kiểm tra retrieval offline (`0.64 >= 0.2`) | ⏸️ | Chưa hỏi live |
| 14 | chuan dau ra ngoai ngu xet tot nghiep can may diem IELTS | `chuẩn đầu ra ngoại ngữ xét tốt nghiệp cần mấy điểm IELTS?` | Chương trình chuẩn IELTS từ 4.5, chương trình chất lượng cao từ 5.5 trở lên | ✅ | Phiên `9576f074` (`Δts=5.84s`) |
| 15 | xin giay xac nhan sinh vien va bang diem o dau | `Xác nhận sinh viên và bảng điểm ở đâu?` | Gửi yêu cầu trực tuyến qua mục Một cửa; sau 2 ngày làm việc mang thẻ đến quầy Một cửa nhận | ✅ | Phiên `5ad16685` (`Δts=5.31s`) |
| 16 | đóng học phí trễ hạn có bị khóa tài khoản không | `đóng học phí trễ hạn có bị khóa tài khoản không?` | Trễ hạn không gia hạn sẽ bị tạm khóa quyền đăng ký môn kỳ sau và không xếp lịch thi | ✅ | Phiên `9576f074` (`Δts=5.97s`) |
| 17 | em làm rơi mất thẻ sinh viên thì xin cấp lại tốn bao nhiêu tiền | `Em làm rơi mất thẻ sinh viên thì xin cấp lại tối thiểu bao nhiêu tiền?` | Lệ phí cấp lại 50 nghìn đồng, khai báo trên cổng thông tin hoặc Phòng Công tác Sinh viên | ✅ | Phiên `9576f074` (`Δts=5.85s`); nghe nhầm nhẹ `"tốn"` → `"tối thiểu"` |
| 18 | học xong năm nhất em muốn chuyển ngành hoặc học song ngành cần điều kiện gì | Chưa hỏi live trong phiên cuối | Đã kiểm tra retrieval offline (`0.54 >= 0.2`) | ⏸️ | Chưa hỏi live |
| 19 | giá vàng hôm nay bao nhiêu tiền một lượng [Ngoài phạm vi] | `Giá vàng hôm nay là bao nhiêu?` | Xin lỗi, mình chưa có thông tin này trong tài liệu. Gợi ý hỏi về học vụ | 🚫 | Phiên `5ad16685` (`Δts=4.66s`) |
| 20 | thời tiết Hà Nội ngày mai có mưa không [Ngoài phạm vi] | Chưa hỏi live trên KB mới | Đã kiểm tra offline (`0.00 < 0.2`) và đã test từ chối đúng trên phiên KB cũ `8f83b865` | ⏸️ | Chưa hỏi lại ở phiên cuối |
| 21 | kết quả trận bóng đá tối qua đội nào thắng [Ngoài phạm vi] | `kết quả trận bóng đá tối qua đội nào thắng?` | Xin lỗi, mình chưa có thông tin này trong tài liệu. Gợi ý hỏi quy chế học vụ | 🚫 | Phiên `9576f074` (`Δts=3.88s`) |
| 22 | ký túc xá có cho nấu ăn trong phòng không [Ngoài phạm vi] | `ký túc xá có bao nhiêu Có cho nấu ăn trong phòng không?` | Xin lỗi, mình chưa có thông tin này trong tài liệu. Gợi ý hỏi chủ đề học vụ khác | 🚫 | Phiên `9576f074` (`Δts=5.85s`) |

## 3. Tổng hợp

| Chỉ số | Giá trị |
| --- | --- |
| Trả lời đúng tài liệu (trong phạm vi, trên số câu đã hỏi live) | 10 / 10 (8/8 câu ở `9576f074` + 2/2 câu ở `5ad16685`; 8 câu còn lại mới kiểm tra offline) |
| Từ chối đúng (ngoài phạm vi, trên số câu đã hỏi live) | 3 / 3 (2/2 câu ở `9576f074` + 1/1 câu ở `5ad16685`; 1 câu còn lại đạt offline) |
| Câu bịa thông tin | 0 |
| Lỗi STT / nhận dạng giọng nói làm hỏng câu trả lời | 0 / 13 câu đã hỏi live (có lỗi nhận dạng từ đơn lẻ nhưng không làm sai câu trả lời) |
| Thời gian hoàn tất một lượt nói trung bình (`Δts` trong JSONL) | 5.08s (trên 10 lượt phiên `9576f074`; đây là tổng thời gian từ lúc bắt đầu phản hồi tới khi nói xong câu trả lời, do log terminal TTFB không lưu ra file) |

## 4. Phân tích lỗi & Đối chiếu Bài nâng cao E

### Ba lỗi tiêu biểu quan sát được từ các phiên chạy thật

1. **Lỗi 1 — Nghe nhầm âm tiết tiếng Việt ở các từ ít phổ biến:** Ở phiên `9abf96b3`, `"Mỗi kỳ... tín chỉ"` bị ghi nhận thành `"Mobi... tỉnh chỉ"`; ở phiên `5ad16685`, `"khuyến khích"` bị ghi nhận thành `"Quy tắc"` và `"Chuẩn"` thành `"lần"`; ở phiên `9576f074`, `"tốn bao nhiêu"` thành `"tối thiểu bao nhiêu"`. — *Nguyên nhân:* Môi trường mic/phát âm nhanh với từ ghép gần âm. — *Cách đã sửa hoặc đề xuất sửa:* Vì `GeminiLiveLLMService` hiểu trực tiếp âm thanh đầu vào và `knowledge.py` tách bigram không dấu, các câu trên vẫn gọi đúng `search_knowledge`; có thể dùng mic gần hơn và bổ sung thêm từ đồng nghĩa vào heading trong `knowledge/faq.md`.
2. **Lỗi 2 — Nhiễu nền / từ ngoại lai kích hoạt lượt giả khi `VAD_STOP_SECS` quá nhỏ hoặc mới mở kết nối:** Ở phiên `9abf96b3` (`0.2s`), tiếng tạp âm cuối phiên bị nhận thành `"la batterie"`; ở phiên `cfd2d0b7`, tạp âm đầu phiên bị nhận thành `"¿Qué?"`, `"¿Qué más, güey?"` và cắt lời câu chào (`"interrupted": true`). — *Nguyên nhân:* `VAD_STOP_SECS=0.2` kết thúc lượt quá nhạy trước tạp âm ngắn và tiếng loa dội đầu phiên. — *Cách đã sửa hoặc đề xuất sửa:* Tăng `VAD_STOP_SECS` lên `0.6` (loại bỏ hoàn toàn lượt tạp âm cuối phiên ở `5ad16685` và `9576f074`) và dùng tai nghe khi kết nối.
3. **Lỗi 3 — Dư âm câu lặp/ngập ngừng lọt vào đầu câu hỏi:** Ở phiên `9576f074` câu 22 (`"ký túc xá có bao nhiêu Có cho nấu ăn trong phòng không?"`) và `cfd2d0b7` câu 5 (`"con áo. Mỗi kỳ..."`), phần nói dở trước khi sửa câu được gộp chung vào một lượt. — *Nguyên nhân:* Khi tăng `VAD_STOP_SECS` lên `0.6–1.0s`, nếu người dùng tự sửa ý giữa chừng mà chưa nghỉ đủ lâu, toàn bộ đoạn nói được gửi trong một turn. — *Cách đã sửa hoặc đề xuất sửa:* LLM vẫn lọc được ý chính để trả lời/từ chối đúng (`found=false`); nếu cần câu hỏi sạch hơn có thể nghỉ ngắn hơn `0.6s` hoặc đọc dứt khoát từng câu.

### Đối chiếu Bài nâng cao E (`GeminiLiveLLMService` vs pipeline cascade)

- **Nguyên tắc số liệu:** Phần này chỉ đối chiếu dựa trên số liệu và hành vi đo thật trên các phiên **Gemini Live** (`9abf96b3`, `5ad16685`, `cfd2d0b7`, `1f984ef1`, `9576f074`); không bịa số đo live của pipeline cascade khi không chạy trực tiếp.
- **Kết quả đo thực tế trên Gemini Live:** Hệ thống chạy ổn định hoàn toàn chỉ với 1 `GEMINI_API_KEY`, đạt **10/10 câu trong phạm vi trả lời đúng** và **3/3 câu ngoài phạm vi từ chối chuẩn (0 câu bịa thông tin)** trên tổng số câu đã hỏi live, tổng thời gian hoàn tất một lượt nói trung bình khoảng **4.4–5.4 giây** (đã bao gồm thời gian bot đọc hết câu trả lời 1–3 câu). Giọng tiếng Việt liền mạch và giữ nguyên cơ chế grounding qua tool `search_knowledge`, trong khi đánh đổi ở việc log JSONL chỉ ghi transcript text ở mức câu (không tách riêng TTFB từng chặng STT/LLM/TTS như cascade).
