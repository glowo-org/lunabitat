---
id: D-022
kind: decision
title: Đề chỉ giữ trọng tâm; kiến thức cần có mở ra ở panel bên cạnh
summary: Bạn thấy các bài CV sửa theo D-020 giảng lại cả những thứ người học đã phải biết, nên trọng tâm bị chìm; đề xuất viết gọn như bản đang chạy, thêm một hai hình cho trọng tâm, và đưa kiến thức nền vào cửa sổ nổi dùng chung.
level: owner
status: accepted
area: problems
links: [D-020, D-021, F-012, F-014, M-007]
updated: 2026-12-22
---
**Problem**: Bạn so ba bản của `contrast-stretch` và `convex-hull` (2026-12-22): bản mới dành phần lớn độ dài cho min–max, phân vị, hướng rẽ. Tám trong mười bài CV đã sửa dài gấp 2 đến 5 lần bản đang chạy, chưa kể chú thích hình.

**Story**: "ma sát để bắt đầu luyện quá lớn"; "không phải khoá học dạng bài giảng".

**Options**:
- A. **Đề gọn và cửa sổ khái niệm** (hướng của bạn). Lần đầu nhắc tới một khái niệm thì cụm từ đó bấm được, mở cửa sổ nổi có tab dọc; khái niệm viết chung cho nhiều bài và dẫn sang nhau được; "See why" của Shorts mở cùng cửa sổ. Thí điểm hai bài trên, bạn duyệt rồi mới sửa tiếp.
- B. **Chỉ cắt gọn**, không có cửa sổ: rẻ nhất, nhưng quên khái niệm nào thì phải tự đi tìm.

**Recommendation**: A.

**Owner chọn**: A (2026-12-22), thí điểm hai bài trên rồi duyệt, với bốn quy tắc:
1. Quy ước cần để được AC luôn nằm trong đề. Người đã nắm kiến thức nền giải được bài mà không cần bấm gì.
2. Bài không dẫn tới khái niệm mà chính nó đang dạy hoặc kiểm tra.
3. Bài đã có trên prod: chữ không quá 1,5 lần bản đó; một hình, nhiều nhất hai, chỉ vẽ trọng tâm. Bài mới thì cân nhắc sao cho phù hợp.
4. Thuật toán giải được bài (Andrew, bọc quà) được nhắc tên; phần giải nghĩa chỉ mở sau khi bài được AC.

Bạn duyệt bản thí điểm hai bài ngày 2026-12-22. Khái niệm mở ở panel bên phải thay cho cửa sổ nổi; bố cục ở F-014. 13 bài đại số tuyến tính bạn đã duyệt giữ nguyên; bạn đổi ý này tối 2026-12-22: chúng cũng cần viết gọn, thử ba bài trước. Cả 25 bài xong ngày 2026-12-25 (PR 62).
