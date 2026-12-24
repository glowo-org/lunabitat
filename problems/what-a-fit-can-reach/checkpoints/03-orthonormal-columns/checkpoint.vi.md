---
title: Với các cột trực chuẩn
label_Q: "Ma trận $Q$ của $A = QR$ với $A = {{ two.A | tex }}$, theo Gram–Schmidt, cột thứ nhất trước: ba hàng, mỗi hàng hai ô"
label_R: "Ma trận tam giác $R$ của $A = QR$, với đường chéo dương: hai hàng, mỗi hàng hai ô"
label_c: "Vế phải $Q^\top b$ của $R\,w = Q^\top b$ với $b = {{ two.b | tex }}$: $q_1 \cdot b$ ở ô trên, $q_2 \cdot b$ ở ô dưới"
label_w: "Các lượng $w$ của phép khớp $A\,w \approx b$, từ $R\,w = Q^\top b$: $w_1$ ở ô trên, $w_2$ ở ô dưới"
---
Phép chiếu gắn với mặt phẳng, không gắn với hai mũi tên dùng để mô tả mặt phẳng đó. Vậy hãy mô tả mặt phẳng của các mẫu bằng những mũi tên tốt hơn. [Gram–Schmidt](concept:gram-schmidt), trong *Six Numbers, One Rotation*, biến $a_1$ và $a_2$ thành $q_1$ và $q_2$: vẫn trong mặt phẳng đó, có độ dài 1 và vuông góc với nhau.

$$
A = {{ two.A | tex }} \qquad b = {{ two.b | tex }}
$$

![Hai mẫu và mảnh ảnh của bạn, vẫn như ở checkpoint 2.](figure:two_given)

## Hai thừa số $Q$ và $R$

Đặt $q_1$ và $q_2$ làm các cột của một ma trận $Q$. Nhân tử tam giác đi cùng với nó được gọi là $T$ trong bài kia, vì ở đó $R$ là phép quay. Ở mọi nơi khác, nó được gọi là $R$:

$$
A = QR \qquad R = \begin{bmatrix} \lVert a_1 \rVert & q_1 \cdot a_2 \\ 0 & \lVert u_2 \rVert \end{bmatrix}
$$

Ở đây $u_2$ là phần còn lại của $a_2$ sau khi bỏ đi hình chiếu của nó lên $q_1$. Mọi ma trận $A$ có các cột độc lập đều có một **phân tích QR (QR factorisation)** như vậy.

Nhờ nó, các lượng $w$ của tổ hợp tốt nhất $A\,w \approx b$ là nghiệm của một hệ đã có sẵn dạng tam giác:

$$
R\,w = Q^\top b
$$

## Cần nộp

- $Q$: ba hàng, mỗi hàng hai ô, $q_1$ ở cột bên trái. $q_1$ cùng hướng với $a_1$.
- $R$: hai hàng, mỗi hàng hai ô, gõ cả số 0. Hai số trên đường chéo đều dương.
- $Q^\top b$: $q_1 \cdot b$ ở ô trên, $q_2 \cdot b$ ở ô dưới.
- $w$: $w_1$ ở ô trên, $w_2$ ở ô dưới.

## Ghi chú

Một cách kiểm tra trước khi gửi: $Q\,R$ phải cho lại đúng $A$ của bạn.
