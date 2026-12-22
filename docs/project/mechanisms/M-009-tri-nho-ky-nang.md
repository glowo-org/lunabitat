---
id: M-009
kind: mechanism
title: Cách tính kỹ năng nào sắp phai
summary: Trí nhớ của mỗi kỹ năng được tua lại từ lịch sử nộp bài theo mô hình FSRS-6; một ngày tính một lần ôn, và không lưu gì thêm.
level: owner
status: accepted
area: problems
links: [D-017, F-005, F-012]
updated: 2026-12-22
---
- Một kỹ năng được tính là **đã học** khi bạn giải xong một bài luyện nó. Nó **phai** khi khả năng còn nhớ xuống dưới 90%.
- **Một ngày là một lần ôn**: mọi việc làm trong ngày cho một kỹ năng gộp lại. Ngày đổi lúc 4 giờ sáng.
- Đúng ngay lần nộp đầu thì nhớ lâu hơn đúng sau vài lần sai. Sai từ hai lần trở lên mà không giải được trong ngày là **quên**: kỹ năng chờ ôn ngay.
- **Bài chốt của khối không tính**, dù qua hay trượt (F-010): kỹ năng chỉ được học và ôn bằng bài luyện và bài ngắn.
- **Không tính**: lỗi chạy (thường do gõ nhầm), một lần sai lẻ, và những lần nộp sau khi đã AC.
- Bài khó hơn giữ hộ một phần kỹ năng nền đã học; nó không dạy thay kỹ năng nền.
- Bài có nhiều kỹ năng mà trượt thì mỗi kỹ năng chỉ chịu một phần, vì không biết sai ở đâu.
- **Bài ngắn**: các câu trong ngày của một kỹ năng gộp thành một lần ôn. Sai một câu chưa tính là quên. Mở gợi ý, hoặc đúng mà không chắc, thì tính nhẹ hơn; đoán trúng thì tính như sai.
- **"I never learnt this"**: kỹ năng quay về chưa học, cho tới khi bạn giải lại một bài luyện nó. Câu bị báo khó hiểu hoặc sai thì không hỏi lại tới khi được viết lại, và câu trả lời vừa rồi không tính.

Tính ở `web/src/lib/memory/`, đọc dữ liệu ở `web/src/lib/server/memory.ts`.
