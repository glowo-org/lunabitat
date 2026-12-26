---
title: Được phép nhầm bao nhiêu
label_need: "Trong mỗi 1 000 ảnh thật, bộ lọc mới được gắn cờ nhiều nhất bao nhiêu ảnh, để ít nhất {{ want }}% số ảnh có cờ là do AI tạo"
---
Ta quay lại trang web thứ nhất, nơi chỉ {{ rare }}% số ảnh được đăng lên là do AI tạo. Những người quản lý trang muốn xoá mọi ảnh có cờ (flag). Với bộ lọc (filter) đang dùng, làm vậy sẽ gây hại cho nhiều người đã tự tay chụp ảnh của mình.

Vì vậy họ yêu cầu một bộ lọc mới, và đặt ra một điều kiện: ít nhất {{ want }}% số ảnh có cờ phải là ảnh do AI tạo.

Bộ lọc mới tìm ra được nhiều ảnh do AI tạo như bộ lọc cũ: nó gắn cờ {{ hit }}% số ảnh đó. Nhưng nó gắn cờ ít ảnh thật hơn. Bộ lọc cũ gắn cờ {{ 10 * mistaken }} ảnh trong mỗi 1 000 ảnh thật.

![Trang thứ nhất với bộ lọc mới. Chưa biết nó gắn cờ bao nhiêu phần trăm số ảnh thật.](figure:new_filter)

## Cần nộp

Trong mỗi 1 000 ảnh thật, bộ lọc mới được gắn cờ nhiều nhất bao nhiêu ảnh mà vẫn thoả điều kiện. Con số này không nhất thiết là số nguyên.

<!-- hints -->
Với bộ lọc mới, bạn đếm được những cờ nào?

<!-- hint -->
Được phép thêm bao nhiêu cờ trên ảnh thật vào số đó?
<!-- /hints -->
