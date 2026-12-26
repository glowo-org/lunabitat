---
title: Cái giá của điểm ảnh đầu tiên
label_w1: "Bề rộng $w$ của hộp có IoU giảm ${{ show.c }}$ điểm trên mỗi điểm ảnh khi vật bắt đầu trượt sang một bên"
---
Hãy lấy một hộp (box) khác. Bạn không biết bề rộng $w$ của nó. Lúc đầu, hộp vừa khít vật (object): hai hình có cùng kích thước và nằm ở cùng một chỗ. Rồi vật chỉ trượt sang một bên, không lên cũng không xuống.

![Hộp (xanh dương) và vật (cam) sau quãng trượt $x$ điểm ảnh. Hình không vẽ đúng tỉ lệ.](figure:another_box)

IoU lại tính theo điểm (point), từ 0 đến 100. $I$ là diện tích phần giao, và $U$ là diện tích phần hợp:

$$
\text{IoU} = 100 \cdot \frac{I}{U}
$$

Điểm ảnh đầu tiên làm mất bao nhiêu? Đó lại là một độ dốc (slope), nhưng lần này tính trên mỗi điểm ảnh của quãng trượt, không phải mỗi khung hình (frame). Độ dốc được lấy ở lúc bắt đầu, tại $x = 0$: phần mất đi trên trọn một điểm ảnh thì hơi khác.

Với hộp này, lúc bắt đầu, IoU giảm ${{ show.c }}$ điểm trên mỗi điểm ảnh.

## Cần nộp

Bề rộng $w$ của hộp, tính bằng điểm ảnh. Chiều cao của nó không ảnh hưởng gì.

<!-- hints -->
Đặt một chữ cho chiều cao, rồi $I$ và $U$?

<!-- hint -->
Tử số và mẫu số đều thay đổi: tại $x = 0$, mỗi cái làm mất bao nhiêu?
<!-- /hints -->
