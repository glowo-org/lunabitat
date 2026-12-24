## Một tích cho cả bảng

$$
Q = P\,M^\top = {{ P | tex }} {{ Mt | tex }} = {{ Q | tex }}
$$

Khi các điểm là hàng, ma trận của ánh xạ đứng bên phải chúng, ở dạng chuyển vị (transpose). Trong numpy đây là `Q = P @ M.T`.

![Hàng 1 của $P$ (xanh dương) là điểm $p_1$ của bạn. Nó gặp cột 1 của $M^\top$ (cam), chính là hàng 1 của $M$.](figure:one_product)

Vì sao phải chuyển vị? Mỗi phần tử của $M p_1$ là một **hàng** của $M$ nhân vô hướng với $p_1$. Nhưng trong một tích, hàng $p_1^\top$ gặp các **cột** của ma trận bên phải nó. Vậy các hàng của $M$ phải được viết thành cột, và đó là $M^\top$. Với một điểm duy nhất:

$$
(M p)^\top = p^\top M^\top
$$

## Tích trông cũng đúng y như vậy

$M$ là ma trận vuông, nên `P @ M` cũng chạy được, và bảng nó cho ra có cùng kích thước với $Q$:

$$
P\,M = {{ PM | tex }}
$$

Không lỗi, không cảnh báo, sáu con số trông rất hợp lý. Nhưng ở đây các hàng của $P$ gặp các cột của $M$, nên hàng $i$ là điểm $M^\top p_i$: các điểm của bạn đã đi qua một ánh xạ khác.

## Tiếp theo

Chuyện gì xảy ra khi hai ánh xạ tác động lên bảng, cái này nối tiếp cái kia?
