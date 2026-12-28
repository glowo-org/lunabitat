---
title: Từng ảnh một
label_first: "Mỗi ảnh có xác suất đạt là {{ show.c }}, dù các ảnh trước nó thế nào: xác suất để ảnh thứ {{ n }} là ảnh đạt đầu tiên"
---
Với khách tiếp theo, chương trình tạo ảnh (image generator) chỉ tạo một ảnh. Tiệm xem ảnh đó. Nếu ảnh hỏng, chương trình tạo một ảnh khác, và cứ thế tiếp tục. Tiệm dừng ở ảnh đạt đầu tiên.

![Chưa ai xem các ảnh này. Tiệm có dừng ở ảnh thứ {{ n }} không?](figure:one_by_one)

Mỗi lần thử vẫn là một ảnh, của cùng chương trình đó. Ảnh nào cũng có xác suất đạt là {{ show.c }}, dù các ảnh trước nó thế nào.

## Cần nộp

Xác suất để ảnh thứ {{ n }} là ảnh đạt đầu tiên.

Đây là một số từ 0 đến 1, không phải phần trăm.
