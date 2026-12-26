---
id: IS-004
kind: issue
title: Vài bộ test chưa khớp với đề
summary: Đã sửa (2026-12-26). Binary Opening từng báo quá thời gian cho lời giải đúng; bốn bài khác có lỗi mà không test nào bắt được, hoặc đề và test lệch nhau.
level: owner
status: resolved
area: problems
severity: medium
links: [D-022, W-021]
updated: 2026-12-26
---
Các agent viết gọn 44 bài CV thấy những chỗ này. Bạn đồng ý cho sửa cả năm ngày 2026-12-26.

1. **Binary Opening**: đề nói $r \le 12$, một test lại dùng $r = 24$, nên lời giải đúng bị báo quá thời gian. Đề giờ ghi $r \le 24$, giới hạn nới từ 5 lên 14 lần lời giải mẫu. Khác đề xuất ban đầu (test về 12, nới lên 8 lần): đo trên Pi thì ở $r = 12$ có lời giải đúng chậm ngang cách chậm, còn ở 24 hai bên cách nhau rõ.
2. **Homography**: thêm test có nhiễu với các điểm sát nhau, xa gốc toạ độ; bỏ bước chuẩn hoá thì trượt.
3. **Histogram Equalization**: thêm test mà `np.round` cho kết quả khác.
4. **RGB to HSV**: bộ chấm nhận góc màu bằng đúng 360°, kèm một test chạm tới đó.
5. **Max Pooling**: đề ghi cửa sổ tối đa 5, đúng với test.
