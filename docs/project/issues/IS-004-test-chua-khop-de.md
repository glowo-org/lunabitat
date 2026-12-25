---
id: IS-004
kind: issue
title: Vài bộ test chưa khớp với đề
summary: Binary Opening báo quá thời gian cho một lời giải đúng; vài bài khác có lỗi mà đề nhắc tới nhưng không test nào bắt được.
level: owner
status: open
area: problems
severity: medium
asks: Đồng ý cho Claude sửa test của năm bài này (chữ trong đề không đổi)
links: [D-022, W-021]
updated: 2026-12-26
---
Các agent viết gọn 44 bài CV thấy những chỗ này. Chưa sửa, vì động tới test.

1. **Binary Opening** (nặng nhất): đề nói $r \le 12$, một test lại dùng $r = 24$. Lời giải đúng, theo đúng cách trang gợi ý, vẫn bị báo quá thời gian. *Đề xuất*: đổi test đó về $r = 12$ và nới giới hạn từ 5 lên 8 lần lời giải mẫu; đã thử, lời giải đúng thì đạt, cách chậm vẫn trượt.
2. **Homography**: bỏ qua bước chuẩn hoá mà vẫn suýt đạt. *Đề xuất*: thêm một test có nhiễu với các điểm nằm sát nhau, xa gốc toạ độ.
3. **Histogram Equalization**: làm tròn bằng `np.round` vẫn đạt, dù đề nhắc là sai. *Đề xuất*: thêm một test.
4. **RGB to HSV**: bộ chấm có thể từ chối góc màu đúng bằng 360°. Test hiện nay chưa gặp. *Đề xuất*: so góc theo vòng tròn.
5. **Max Pooling**: đề cho cửa sổ rất lớn, test chỉ tới 5. *Đề xuất*: ghi giới hạn đúng với test.
