---
title: "Hạng thấp: cạnh gần nhất"
label_A1: "$A_1$: ma trận hạng 1 có $\lVert A - A_1 \rVert_F$ nhỏ nhất, với $A = {{ A | tex }}$, từng phần tử một: ba hàng, mỗi hàng hai ô. Gõ phân số như `11/17`"
label_kept: "$\lVert A_1 \rVert_F^2 \,/\, \lVert A \rVert_F^2$: tổng bình phương sáu phần tử của $A_1$ chia cho tổng bình phương sáu phần tử của $A$, một số từ 0 đến 1"
---
Trên một cạnh (edge) thẳng, mọi gradient của cửa sổ nằm trên cùng một đường thẳng đi qua gốc toạ độ. Ma trận của một cửa sổ như vậy có **hạng (rank) 1**: mọi hàng đều là bội của cùng một hàng. Cửa sổ thứ nhất của bạn thì không như vậy:

$$
A = {{ A | tex }}
$$

![Ba gradient của bạn, vẽ từ cùng một điểm. Số ở đầu mũi tên là số của điểm ảnh.](figure:gradients_a)

**Chuẩn Frobenius (Frobenius norm)** $\lVert M \rVert_F$ của một ma trận là căn bậc hai của tổng bình phương các phần tử của nó, và khoảng cách giữa hai ma trận là chuẩn Frobenius của hiệu của chúng.

## Cần nộp

- $A_1$: ma trận hạng 1 gần $A$ nhất. Ba hàng, mỗi hàng hai ô.
- $\lVert A_1 \rVert_F^2 \,/\, \lVert A \rVert_F^2$: tỉ lệ của cửa sổ mà cạnh này giữ lại. Một số.
