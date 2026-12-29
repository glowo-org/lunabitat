---
title: Bốn ảnh cùng lúc
label_sheet: "Mỗi ảnh có xác suất đạt là {{ show.c }}, dù các ảnh khác thế nào: xác suất để có đúng {{ k }} ảnh đạt trong 4 ảnh của một tờ"
---
Tiệm cần một tấm poster có chữ {{ word }}, và chương trình tạo ảnh (image generator) tạo bốn ảnh cùng lúc. Tiệm gọi bốn ảnh đó là một **tờ (sheet)**:

![Một tờ của một ngày khác. Tờ này có {{ [0, 2, 3, 1][k] }} ảnh đạt.](figure:a_sheet)

Mỗi **lần thử (try)** là một ảnh. Tiệm đã xem rất nhiều ảnh. Với từ nào cũng vậy, cứ {{ of }} ảnh thì có {{ good }} ảnh đạt. Vậy mỗi ảnh có xác suất đạt là {{ show.c }}.

Chương trình bắt đầu mỗi ảnh từ những số ngẫu nhiên mới. Vì vậy các lần thử độc lập (independent) với nhau: biết một ảnh đạt hay hỏng không cho bạn biết gì về các ảnh khác.

## Cần nộp

Xác suất để tờ tiếp theo có đúng {{ k }} ảnh đạt trong bốn ảnh, không hơn và không kém.

Đây là một số từ 0 đến 1, không phải phần trăm.

<!-- hints -->
Vẽ thử hai tờ khác nhau mà cùng đúng yêu cầu.

<!-- hint -->
Để không sót tờ nào: đánh số bốn chỗ từ 1 đến 4.
<!-- /hints -->
