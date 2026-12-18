---
title: Với các cột trực chuẩn
label_Q: "Ma trận $Q$ của $A = QR$ với $A = {{ two.A | tex }}$, theo Gram–Schmidt, cột thứ nhất trước: ba hàng, mỗi hàng hai ô"
label_R: "Ma trận tam giác $R$ của $A = QR$, với đường chéo dương: hai hàng, mỗi hàng hai ô"
label_c: "Vế phải $Q^\top b$ của $R\,w = Q^\top b$ với $b = {{ two.b | tex }}$: $q_1 \cdot b$ ở ô trên, $q_2 \cdot b$ ở ô dưới"
label_w: "Các lượng $w$ của phép khớp $A\,w \approx b$, từ $R\,w = Q^\top b$: $w_1$ ở ô trên, $w_2$ ở ô dưới"
---
## Cùng mặt phẳng, những mũi tên tốt hơn

Rắc rối của checkpoint trước đến từ một con số: $a_1 \cdot a_2$ khác 0. Nhưng phép chiếu thuộc về mặt phẳng, chứ không thuộc về hai mũi tên mà bạn tình cờ dùng để mô tả nó. Hai mũi tên bất kỳ trải ra cùng một mặt phẳng đều cho cùng một $P$. Vậy hãy chọn những mũi tên tốt hơn.

Bạn biết cách tạo ra chúng. Quá trình Gram–Schmidt (Gram–Schmidt process), từ bài *Six Numbers, One Rotation*, nhận $a_1$ và $a_2$ và cho ra hai mũi tên có độ dài 1 vuông góc với nhau:

$$
q_1 = \frac{a_1}{\lVert a_1 \rVert} \qquad u_2 = a_2 - (q_1 \cdot a_2)\,q_1 \qquad q_2 = \frac{u_2}{\lVert u_2 \rVert}
$$

$q_1$ và $q_2$ trải ra mặt phẳng của $a_1$ và $a_2$. Đặt chúng vào các cột của một ma trận $Q$. Ba con số mà phương pháp gặp trên đường đi được đưa vào một ma trận tam giác, và hai ma trận cùng nhau cho lại $A$:

$$
A = QR \qquad R = \begin{bmatrix} \lVert a_1 \rVert & q_1 \cdot a_2 \\ 0 & \lVert u_2 \rVert \end{bmatrix}
$$

Bài *Six Numbers, One Rotation* gọi ma trận tam giác là $T$, vì ở đó chữ $R$ đã được dùng cho một phép quay. Ở mọi nơi khác nó là $R$, và phép phân tích này được gọi là **QR**.

![Hai mẫu và mảnh ảnh của bạn một lần nữa, giống như ở checkpoint trước.](figure:two_given)

<!-- page -->

## Các cột trực chuẩn làm gì với phép khớp

Các cột của $Q$ là trực chuẩn (orthonormal), nên $Q^\top Q = I$, như trong bài *The Transpose Leads Back*. Thay $A = QR$ vào hai vế của hệ phương trình chuẩn:

$$
A^\top A = R^\top Q^\top Q\,R = R^\top R \qquad A^\top b = R^\top Q^\top b
$$

Hệ phương trình chuẩn giờ là $R^\top R\,w = R^\top Q^\top b$. Ma trận $R^\top$ đứng ở đầu cả hai vế. Nó có nghịch đảo, vì đường chéo của $R$ dương. Bỏ nó đi ở cả hai vế:

$$
R\,w = Q^\top b
$$

Hai điều đã trở nên dễ dàng.

- **Vế phải** là hai tích vô hướng, $q_1 \cdot b$ và $q_2 \cdot b$.
- **Hệ là hệ tam giác.** Hàng dưới của nó chỉ có một ẩn. Giải nó, thay kết quả vào hàng trên, rồi giải hàng đó. Không cần khử gì, và không cần nghịch đảo gì.

Đây là một ví dụ. Các ma trận

$$
Q = \begin{bmatrix} \tfrac{3}{5} & 0 \\[0.35em] 0 & 1 \\[0.35em] \tfrac{4}{5} & 0 \end{bmatrix} \qquad R = \begin{bmatrix} 5 & 5 \\ 0 & 2 \end{bmatrix}
$$

là các nhân tử của ma trận $A$ có các cột $(3, 0, 4)$ và $(3, 2, 4)$. Hãy khớp mảnh ảnh $b = (7, 4, 1)$.

![Ví dụ viết thành hai hệ có cùng nghiệm. Trái: hệ phương trình chuẩn. Phải: hệ tam giác, với số 0 (xám) cho phép bạn bắt đầu từ hàng dưới.](figure:triangle_cells)

Vế phải là $q_1 \cdot b = \tfrac{21}{5} + \tfrac{4}{5} = 5$ và $q_2 \cdot b = 4$. Hàng dưới nói $2\,w_2 = 4$, nên $w_2 = 2$. Hàng trên nói $5\,w_1 + 5 \cdot 2 = 5$, nên $w_1 = -1$.

## Phép chiếu, với các cột trực chuẩn

Thay $A = QR$ vào cả $P = A\,(A^\top A)^{-1} A^\top$. Mỗi $R$ gặp nghịch đảo của nó, và thứ còn lại là

$$
P = Q\,Q^\top = q_1\,q_1^\top + q_2\,q_2^\top
$$

Hãy đọc vế phải: phép chiếu lên $q_1$ cộng phép chiếu lên $q_2$. Chiếu lên từng cột một rồi cộng: với $a_1$ và $a_2$ thì cách này sai. Với $q_1$ và $q_2$ thì nó đúng, và không cần phép chia nào, vì cả hai đều có độ dài 1.

## Nhiệm vụ

$A$ và $b$ của bạn giống như ở checkpoint trước:

$$
A = {{ two.A | tex }} \qquad b = {{ two.b | tex }}
$$

1. Chạy Gram–Schmidt trên các cột của $A$, cột thứ nhất trước. Viết ra $Q$ và $R$.
2. Tìm vế phải $Q^\top b$.
3. Giải $R\,w = Q^\top b$ để tìm các lượng $w$ của hai mẫu trong mảnh ảnh khớp.

## Cần nộp

- $Q$: ba hàng, mỗi hàng hai ô, $q_1$ ở cột bên trái. $q_1$ cùng hướng với $a_1$, không ngược hướng.
- $R$: hai hàng, mỗi hàng hai ô. Gõ cả số 0. Cả hai số trên đường chéo đều dương.
- $Q^\top b$: $q_1 \cdot b$ ở ô trên, $q_2 \cdot b$ ở ô dưới. Đây là các tích vô hướng với $q_1$ và $q_2$, không phải với $a_1$ và $a_2$.
- $w$: $w_1$ ở ô trên, $w_2$ ở ô dưới.

Checkpoint được chấp nhận khi cả bốn đều đúng. Một cách kiểm tra trước khi gửi: $Q\,R$ phải cho lại $A$ của bạn.
