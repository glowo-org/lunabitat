---
id: F-014
kind: feature
title: Xem kiến thức nền ngay cạnh đề
summary: Trang chia ba phần như Claude Code, sidebar trái để đi lại và giữ các bài đang giải, đề ở giữa, kiến thức nền mở ở panel bên phải.
level: owner
status: shipped
version: v3
area: web
links: [D-022, F-012]
updated: 2026-12-23
---
Hướng của bạn (2026-12-22):

- **Sidebar trái** thay thanh trên cùng: các trang, nút đổi ngôn ngữ, đăng xuất. Bài đã mở và đang định giải nằm ở cụm của nó (Linear Algebra, Computer Vision).
- **Panel phải** hiện kiến thức. Trong đề, lần đầu một khái niệm xuất hiện thì cụm từ đó bấm được; trong một khái niệm cũng bấm được sang khái niệm khác.
- **Mỗi khái niệm là một thẻ độc lập** (bạn chọn trong ba mẫu, 2026-12-22), xem được nhiều thẻ cùng lúc. Bấm vào khái niệm đã có thẻ thì panel đưa tới thẻ đó. Đóng hết thẻ thì panel biến mất.
- **Khái niệm viết một lần, dùng cho nhiều bài.** Tên trên thẻ có thể khác cụm từ trong đề.
- Khái niệm làm lộ lời giải thì khoá tới khi bài được AC (D-022).
- **Tên bài khác nhắc trong đề** bấm được, mở ở tab mới, có dấu bên trái: ✓ đã AC, ✗ đã làm mà chưa AC, ○ chưa làm (bạn đề nghị 2026-12-23).
- "See why" của Shorts mở cùng panel.
- Sidebar gập lại thì chỉ còn nút mở lại.

**Claude chọn khi làm, bạn đã xem và thấy ổn (2026-12-22)**: mở một bài chưa giải thì bài vào sidebar, bấm × để bỏ, bài đã giải có dấu ✓, danh sách theo tài khoản.

**Claude chọn khi dựng thẻ, chờ bạn xem**: panel ẩn đi được mà vẫn giữ các thẻ, nút ở góc phải trên mở lại và ghi số thẻ; thẻ mở từ trong một thẻ khác nằm ngay dưới thẻ đó; sang bài khác thì panel trống.
