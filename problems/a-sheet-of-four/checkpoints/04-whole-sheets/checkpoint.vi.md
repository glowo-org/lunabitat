---
title: Chỉ bán cả tờ
label_cost: "Tiệm mua từng tờ 4 ảnh với giá {{ price }} xu một tờ, cho đến khi một tờ có ít nhất một ảnh đạt. Mỗi ảnh có xác suất đạt là {{ show.c }}, dù các ảnh khác thế nào: số tiền trung bình mà tiệm tốn cho một khách, tính bằng xu"
---
Chương trình tạo ảnh (image generator) là của một công ty, và công ty này đổi cách bán. Họ không bán lẻ từng ảnh nữa. Họ bán từng tờ (sheet) bốn ảnh, mỗi tờ giá {{ price }} xu:

![Một tờ mà chưa ai xem.](figure:a_priced_sheet)

Tiệm mua một tờ và xem nó. Nếu không có ảnh nào đạt, tiệm mua một tờ khác, và cứ thế tiếp tục. Tiệm dừng ngay khi một tờ có ít nhất một ảnh đạt. Bây giờ không còn giới hạn nữa.

Chương trình vẫn như cũ. Mỗi ảnh có xác suất đạt là {{ show.c }}, dù các ảnh khác thế nào, cả trên cùng một tờ lẫn trên những tờ khác.

## Cần nộp

Số tiền mà tiệm tốn cho một khách, tính trung bình trên rất nhiều khách, bằng xu.

Đừng làm tròn thành số xu nguyên. Số thập phân phải đúng đến bốn chữ số thập phân, hoặc bạn gõ luôn phép tính.

<!-- hints -->
Bây giờ mỗi lần thử là gì?

<!-- hint -->
Ngược lại với “ít nhất một ảnh đạt” là gì?
<!-- /hints -->
