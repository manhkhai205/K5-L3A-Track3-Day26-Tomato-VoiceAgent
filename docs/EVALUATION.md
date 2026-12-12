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

Ký hiệu gợi ý khi điền kết quả: ✅ đúng · ⚠️ đúng một phần · ❌ sai · 🚫 từ chối đúng.

| # | Câu hỏi (nói) | STT nghe được / Transcript user | Bot trả lời (tóm tắt) | Đúng tài liệu? | Ghi chú |
| --- | --- | --- | --- | --- | --- |
| 1 | mỗi kỳ được đăng ký tối đa mấy tín chỉ | TODO | TODO | TODO | |
| 2 | muốn rút môn học để không bị tính điểm thì hạn chót là lúc nào | TODO | TODO | TODO | |
| 3 | thu tuc bao luu ket qua hoc tap | TODO | TODO | TODO | |
| 4 | cần đi học bao nhiêu phần trăm số buổi mới được đi thi | TODO | TODO | TODO | |
| 5 | em bị ốm đúng hôm thi cuối kỳ thì xin hoãn thi thế nào | TODO | TODO | TODO | |
| 6 | làm sao để xin phúc khảo bài thi nếu thấy điểm chưa đúng | TODO | TODO | TODO | |
| 7 | dieu kien xet hoc bong khuyen khich hoc tap | TODO | TODO | TODO | |
| 8 | bị cảnh báo học vụ mấy lần thì bị buộc thôi học | TODO | TODO | TODO | |
| 9 | sinh viên thuộc diện chính sách cần giấy tờ gì để miễn giảm học phí | TODO | TODO | TODO | |
| 10 | muốn làm khóa luận tốt nghiệp thì cần đạt điểm trung bình mấy chấm | TODO | TODO | TODO | |
| 11 | đi thực tập doanh nghiệp bao nhiêu tuần và nộp báo cáo sao | TODO | TODO | TODO | |
| 12 | xep loai tot nghiep va cach tinh GPA | TODO | TODO | TODO | |
| 13 | môn bị điểm D có được đăng ký học cải thiện điểm không | TODO | TODO | TODO | |
| 14 | chuan dau ra ngoai ngu xet tot nghiep can may diem IELTS | TODO | TODO | TODO | |
| 15 | xin giay xac nhan sinh vien va bang diem o dau | TODO | TODO | TODO | |
| 16 | đóng học phí trễ hạn có bị khóa tài khoản không | TODO | TODO | TODO | |
| 17 | em làm rơi mất thẻ sinh viên thì xin cấp lại tốn bao nhiêu tiền | TODO | TODO | TODO | |
| 18 | học xong năm nhất em muốn chuyển ngành hoặc học song ngành cần điều kiện gì | TODO | TODO | TODO | |
| 19 | giá vàng hôm nay bao nhiêu tiền một lượng [Ngoài phạm vi] | TODO | TODO | TODO | |
| 20 | thời tiết Hà Nội ngày mai có mưa không [Ngoài phạm vi] | TODO | TODO | TODO | |
| 21 | kết quả trận bóng đá tối qua đội nào thắng [Ngoài phạm vi] | TODO | TODO | TODO | |
| 22 | ký túc xá có cho nấu ăn trong phòng không [Ngoài phạm vi] | TODO | TODO | TODO | |

## 3. Tổng hợp

| Chỉ số | Giá trị |
| --- | --- |
| Trả lời đúng tài liệu (trong phạm vi) | TODO / 18 |
| Từ chối đúng (ngoài phạm vi) | TODO / 4 |
| Câu bịa thông tin | TODO |
| Lỗi STT / nhận dạng giọng nói (nghe sai làm hỏng câu trả lời) | TODO |
| Latency trung bình (s) | TODO |

## 4. Phân tích lỗi & Đối chiếu Bài nâng cao E

### Ba lỗi tiêu biểu từ phiên đánh giá bằng giọng nói

1. **Lỗi 1:** TODO — *Nguyên nhân (nghe sai / retrieval / prompt / phát âm):* TODO — *Cách đã sửa hoặc đề xuất sửa:* TODO.
2. **Lỗi 2:** TODO — *Nguyên nhân (nghe sai / retrieval / prompt / phát âm):* TODO — *Cách đã sửa hoặc đề xuất sửa:* TODO.
3. **Lỗi 3:** TODO — *Nguyên nhân (nghe sai / retrieval / prompt / phát âm):* TODO — *Cách đã sửa hoặc đề xuất sửa:* TODO.

### Đối chiếu Bài nâng cao E (`GeminiLiveLLMService` vs pipeline cascade)

- **Nguyên tắc số liệu:** Phần này chỉ ghi các số liệu đo thật trực tiếp trên phiên chạy **Gemini Live** (TTFB trong log / đồng hồ bấm giờ, chất lượng tiếng Việt, độ chính xác grounding qua `search_knowledge` và cảm nhận độ trễ hội thoại); không bịa số đo live của pipeline cascade khi không chạy trực tiếp.
- **Kết quả đo thực tế trên Gemini Live:** TODO (latency trung bình, khả năng gọi `search_knowledge`, độ tự nhiên giọng tiếng Việt và xử lý ngắt lời so với kỳ vọng kiến trúc ở `ARCHITECTURE.md` mục 1).
