---
title: Vẫn bộ lọc đó, trang web khác
label_worth: "Một cờ trên trang thứ hai đáng tin đến đâu: xác suất để một ảnh có cờ là do AI tạo, từ 0 đến 1"
label_quiet: "Lấy 1 000 ảnh trên trang thứ hai, tất cả đều không có cờ: trung bình bao nhiêu ảnh trong đó do AI tạo"
---
Một trang web thứ hai, nơi mọi người chia sẻ hình nền cho màn hình, dùng chính bộ lọc (filter) đó. Ở đây ảnh do AI tạo rất phổ biến: {{ common }}% số ảnh được đăng lên là do AI tạo, số còn lại là ảnh thật.

Bộ lọc không thay đổi. Nó vẫn gắn cờ (flag) {{ hit }}% số ảnh do AI tạo và {{ mistaken }}% số ảnh thật.

![Một bức ảnh được đăng lên trang thứ hai. Chỉ bước đầu tiên khác với trang thứ nhất.](figure:second_site)

Những người quản lý trang này cũng xem các ảnh **không có** cờ. Họ muốn ghi "ảnh thật" dưới mỗi ảnh đó. Nhưng bộ lọc bỏ sót một số ảnh do AI tạo, nên đôi khi ghi như vậy là sai.

## Cần nộp

- Một cờ trên trang này đáng tin đến đâu: xác suất để một ảnh có cờ là do AI tạo. Một số từ 0 đến 1, không phải phần trăm.
- Lấy 1 000 ảnh trên trang này, tất cả đều không có cờ: trung bình bao nhiêu ảnh trong đó do AI tạo. Đây là một số lượng ảnh, và không nhất thiết là số nguyên.

<!-- hints -->
Không có cờ: gồm hai loại ảnh nào?
<!-- /hints -->
