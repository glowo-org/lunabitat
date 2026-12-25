---
title: Trải rộng bao nhiêu dọc theo một hướng
label_var1: "Phương sai của đám điểm của bạn dọc theo $d_1 = {{ sh.d1 }}$"
label_var2: "Phương sai của đám điểm của bạn dọc theo $d_2 = {{ sh.d2 }}$"
---
Đường chéo của $C$ cho biết đám điểm trải rộng bao nhiêu dọc theo $x$ và dọc theo $y$. Nhưng một đám điểm có thể nằm theo hướng bất kỳ, nên bạn cần biết nó trải rộng bao nhiêu dọc theo mọi hướng.

Một **hướng (direction)** là một vectơ $d$ có độ dài 1. Hàng $i$ của bảng đã trung tâm hoá (centred) $X$ là một điểm nhìn từ trung bình; gọi nó là $r_i$. **Số đo (score)** của điểm đó dọc theo $d$ là tích vô hướng (dot product)

$$
z_i = d \cdot r_i
$$

Số đo cho biết điểm cách trung bình bao xa, chỉ tính dọc theo $d$. Nó âm nếu điểm nằm ở phía bên kia của trung bình. **Phương sai của đám điểm dọc theo $d$** là phương sai (variance) của $N$ số đo của nó (chia cho $N = {{ n }}$).

## Đám điểm của bạn

Từ checkpoint 1, bạn đã có trung bình, bảng đã trung tâm hoá và ma trận hiệp phương sai (covariance matrix):

$$
\mu = {{ mean | tex }} \qquad X = {{ X | tex }} \qquad C = {{ C | tex }}
$$

Đây là hai hướng:

$$
d_1 = {{ sh.d1 }} \qquad d_2 = {{ sh.d2 }}
$$

![Các điểm đặc trưng của bạn và trung bình $\mu$ của chúng (xanh lá). Hai đường thẳng đi qua trung bình, một đường dọc theo $d_1$ (xanh dương) và một đường dọc theo $d_2$ (cam).](figure:two_directions)

## Nhiệm vụ

Tìm phương sai của đám điểm của bạn dọc theo $d_1$, và dọc theo $d_2$.

## Cần nộp

Mỗi hướng một số. Gõ phân số như `23/4`.

<!-- hints -->
Bình phương một số đo, với $r_i = (u, v)$. Những gì hiện ra?

<!-- hint -->
Trung bình của chúng trên mọi điểm: bạn đã gặp các số này chưa?
<!-- /hints -->
