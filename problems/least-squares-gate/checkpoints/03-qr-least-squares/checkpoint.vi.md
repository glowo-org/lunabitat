---
title: "QR: một khung hình đi qua hai thừa số"
label_c: "Các hệ số $c_1$ và $c_2$ của hai cột của $Q = {{ k3.Q | tex }}$ trong phần khớp $p = c_1\,q_1 + c_2\,q_2$ của $b = {{ k3.b | tex }}$: $c_1$ ở ô trên, $c_2$ ở ô dưới"
label_flow: "Luồng bình phương tối thiểu $f = (u, v)$ của khung hình 3, với cửa sổ $A = Q\,R$ có $R = {{ k3.R | tex }}$: $u$ ở ô trên, $v$ ở ô dưới"
label_left: "Tổng bình phương các phần dư của luồng đó"
---
Bộ theo dõi (tracker) phân tích ma trận gradient của nó một lần, $A = Q\,R$, rồi dùng hai thừa số này ở mọi khung hình. $Q$ có hai cột trực chuẩn (orthonormal) $q_1$ và $q_2$, còn $R$ là ma trận tam giác trên. Với cửa sổ của bạn:

$$
Q = {{ k3.Q | tex }} \qquad R = {{ k3.R | tex }}
$$

Ở khung hình 3, ba điểm ảnh cho $I_t = ({{ k3.it_list }})$, nên

$$
b = {{ k3.b | tex }}
$$

![Đường thẳng của ba điểm ảnh ở khung hình 3, mỗi đường mang số của điểm ảnh của nó.](figure:third_frame)

## Cần nộp

- **Phần khớp (fitted part)** của $b$, tức $p = A\,f$ với $f$ là luồng bình phương tối thiểu, cũng là một tổ hợp của hai cột của $Q$: $p = c_1\,q_1 + c_2\,q_2$. Hãy cho biết hai hệ số đó, $c_1$ ở ô trên và $c_2$ ở ô dưới.
- **Luồng bình phương tối thiểu (least-squares flow)** $f = (u, v)$ của khung hình 3: $u$ ở ô trên, $v$ ở ô dưới.
- **Tổng bình phương các phần dư (leftover)** của luồng đó: một số.
