---
id: D-032
kind: decision
title: Nộp lại một bước đã đạt, ở bài có các bước dựa vào nhau
summary: Trong lượt đang làm, bài khai báo các bước dựa vào nhau cho nộp lại bước đã AC; AC mới thay bản cũ, trượt thì bản cũ còn nguyên, bước sau dùng kết quả đó phải chạy lại.
level: owner
status: accepted
area: problems
links: [D-014, D-031]
updated: 2026-12-26
---
**Problem**: Theo D-014, bước đã đạt chỉ xem, không nộp nữa. Bài chẩn đoán thì khác: hỏng ở bước sau có khi phải quay lại sửa bước trước.

**Story**: "dựng lại được kết quả ở quy mô nhỏ, rồi đổi một thứ và đo cho trung thực".

**Owner chọn** (2026-12-26):
- AC mới thay câu trả lời cũ. Nộp lại mà trượt thì AC cũ vẫn giữ.
- Bước sau có dùng kết quả vừa đổi thì được đánh dấu "cần chạy lại", và phải AC lại thì lượt làm mới xong.
- Chỉ những bài có các bước dựa vào nhau mới cho nộp lại; bài khác giữ như D-014.
- Trí nhớ kỹ năng không đổi: bài nộp sau AC không được tính (M-009).
