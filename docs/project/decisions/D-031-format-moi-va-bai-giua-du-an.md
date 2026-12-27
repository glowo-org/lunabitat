---
id: D-031
kind: decision
title: Cách trả lời mới, mục tiêu mới, và bài bắt đầu giữa một dự án
summary: Thêm bốn format (trả lời trên hình, chơi theo lượt, đánh dấu chỗ sai, sửa tại chỗ), hai mục tiêu (phá lời giải sai; chẩn đoán, sửa và nâng model), và bài bắt đầu giữa một dự án đang làm.
level: owner
status: accepted
area: problems
links: [D-011, D-012, D-018, F-009, D-032]
updated: 2026-12-26
---
**Problem**: Gần như bài nào cũng giao một việc từ đầu, rồi nhận code hoặc số. Nghiên cứu thật thì khác: vào giữa một dự án, đọc kết quả, tìm chỗ hỏng, sửa.

**Story**: "đến lúc làm nghiên cứu thì góp được việc ngay, không phải học lại từ đầu".

**Owner chọn** (2026-12-26, bàn ở một phiên riêng):
- **Format** là cách người học làm và điều trang trả lời; **mục tiêu** là điều bài luyện. Mục tiêu chọn format hợp với nó; một bài nhiều bước có thể dùng vài format.
- **Trả lời trên hình**: kéo điểm trên hình, từng điểm được chấm.
- **Chơi theo lượt**: hành động, nhận thông tin mới, số lượt có hạn; code chơi, hoặc người học tự chơi.
- **Đánh dấu chỗ sai** trong code, log, văn bản, hình; có thể kèm lý do.
- **Sửa tại chỗ**: chương trình chạy được nhưng kém, chỉ được sửa vài dòng.
- **Phá lời giải sai**: nộp một đầu vào làm nó sai.
- **Chẩn đoán, sửa và nâng model**: đề không nói hết; đọc kết quả, mổ dữ liệu, thử lại.
- **Bài giữa dự án**: đề nêu việc đã làm và kết quả tới giờ, giao một mục tiêu gần.
- **Điểm**: vẫn có AC, hiện cùng điểm, có thể theo đơn vị riêng. Đo được thì máy đo; AI chỉ chấm phần lập luận, thang 10.
- **Thứ tự**: trả lời trên hình; chơi theo lượt trước khối RL đầu tiên; hai format còn lại cùng bài chẩn đoán đầu tiên; phá lời giải lúc nào cũng được.
- **Bỏ**: lắp ghép khối bằng kéo thả.
