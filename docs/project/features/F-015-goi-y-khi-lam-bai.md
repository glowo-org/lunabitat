---
id: F-015
kind: feature
title: Nút gợi ý khi làm bài, để không đi chệch hướng
summary: Ở checkpoint khó hoặc dễ đi chệch hướng có nút mở dần một đến ba gợi ý như Shorts; mở gợi ý ở bài không ảnh hưởng tới trí nhớ của kỹ năng.
level: owner
status: shipped
version: v3
area: web
links: [D-014, D-017, F-012, M-009, D-022]
updated: 2026-12-24
---
**Vấn đề** (bạn gặp ở `split-along-a-line`, 2026-12-24): tính khoảng cách từ điểm tới đường thẳng, bạn ra đáp số đúng nhưng đi đường vòng rất dài. Trang có một ghi chú chỉ hướng ở cuối, nhưng không ai biết đó là gợi ý.

**Story**: "ma sát để bắt đầu luyện quá lớn, thiếu phản hồi"; khỏi phải mở tab khác để tra hay hỏi AI.

**Bạn chọn** (2026-12-24):
- **Mở gợi ý khi làm bài không ảnh hưởng gì tới trí nhớ của kỹ năng.** Chỉ gợi ý của Shorts mới ảnh hưởng.
- **Nút nằm trong Brief, ngay chỗ câu hỏi vừa dứt**, không đặt ở trang nộp: bạn thường tính xong đáp số rồi mới mở trang nộp.

**Cách làm**:
- Nút Hint mở từng gợi ý một, như Shorts, một đến ba gợi ý.
- **Gợi ý thật ngắn** (bạn chọn 2026-12-24, cho cả bài lẫn Shorts): để lộ một ý, vài từ khoá để kích, không cần câu dẫn. Đọc mơ hồ cũng được, miễn là người học hình dung ra và liên kết được với lời giải; họ vẫn phải suy luận. Gợi ý 2 được dài hơn chút, vì phải mở tới nó nghĩa là câu đủ khó; không chặn cứng số từ. Mẫu của bạn: "chân đường vuông góc của Q trên AB?", rồi "thử đặt hệ quy chiếu khi A là gốc toạ độ".
- **Bài gate không có gợi ý** (bạn chọn 2026-12-24).
- Chỉ viết cho chỗ khó hoặc dễ chệch hướng. Ghi chú nào thật ra là gợi ý thì chuyển vào nút.
- Làm thử ở ba bài đại số đã viết gọn (`split-along-a-line`, `rows-and-transposes`, `rotate-about-centre`), bạn đã duyệt 2026-12-24. Cả 25 bài đại số đã có (PR 62, 2026-12-25); các bài khác có gợi ý khi được viết gọn.
