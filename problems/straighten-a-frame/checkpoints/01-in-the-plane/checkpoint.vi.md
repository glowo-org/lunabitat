---
title: Trước hết, trong mặt phẳng
label_q1: "$q_1$, vectơ độ dài 1 dọc theo $a_1 = {{ plane.a1 | tex }}$: $x$ của nó ở ô trên, $y$ của nó ở ô dưới"
label_u2: "$u_2$, phần còn lại của $a_2 = {{ plane.a2 | tex }}$ khi bỏ đi phần của nó dọc theo $q_1$: $x$ của nó ở ô trên, $y$ của nó ở ô dưới"
label_q2: "$q_2$, vectơ độ dài 1 dọc theo $u_2$: $x$ của nó ở ô trên, $y$ của nó ở ô dưới"
---
Không gian đến ở checkpoint sau. Trong mặt phẳng công thức vẫn như vậy, và trong mặt phẳng bạn vẽ được từng bước của nó. Vì thế hãy bắt đầu ở đó.

## Hai mũi tên chưa phải là một khung

Bạn được hai mũi tên, $a_1$ và $a_2$. Chúng có độ dài nào đó, và giữa chúng có một góc nào đó. Bạn muốn hai mũi tên khác, $q_1$ và $q_2$: mỗi mũi tên dài 1, và hai mũi tên vuông góc với nhau. *The Transpose Leads Back* gọi một cặp như vậy là **trực chuẩn (orthonormal)**. Trong bài này ta cũng gọi nó là một **khung (frame)**.

Có rất nhiều khung. Công thức chọn một khung trong số đó bằng cách tin $a_1$ nhất: $q_1$ giữ hướng của $a_1$.

## Ba bước

![Một ví dụ: $a_1 = (2, 0)$ và $a_2 = (3, 2)$. Thanh tím ở hình giữa là phần của $a_2$ dọc theo $q_1$, và mũi tên xanh lục $u_2$ là phần còn lại của $a_2$.](figure:three_moves)

Hãy nhìn ba hình từ trái sang phải.

**Bước 1: đưa mũi tên thứ nhất về độ dài 1.**

$$
q_1 = \frac{a_1}{\lVert a_1 \rVert}
$$

Trong ví dụ $\lVert a_1 \rVert = 2$, nên $q_1 = (1, 0)$.

**Bước 2: bỏ khỏi mũi tên thứ hai phần của nó dọc theo $q_1$.** Trong *Along the Line and Away from It* bạn đã tách một vectơ thành hai mảnh: mảnh dọc theo một hướng, và mảnh vuông góc với hướng đó. Hãy tách $a_2$ như vậy, với hướng $q_1$. Mảnh dọc theo $q_1$ là $(q_1 \cdot a_2)\,q_1$. Bỏ nó đi, và gọi phần còn lại là $u_2$:

$$
u_2 = a_2 - (q_1 \cdot a_2)\, q_1
$$

$u_2$ vuông góc với $q_1$. Trong ví dụ $q_1 \cdot a_2 = 3$, mảnh dọc theo $q_1$ là $(3, 0)$, và $u_2 = (3, 2) - (3, 0) = (0, 2)$.

**Bước 3: đưa phần còn lại về độ dài 1.**

$$
q_2 = \frac{u_2}{\lVert u_2 \rVert}
$$

Trong ví dụ $\lVert u_2 \rVert = 2$, nên $q_2 = (0, 1)$.

Ba bước này là **quá trình Gram–Schmidt (Gram–Schmidt process)** cho hai vectơ.

Trong ví dụ $a_1$ nằm trên trục $x$, nên khung chính là hai trục, và bạn có thể đoán ra nó. $a_1$ của bạn thì nằm nghiêng.

## Hai mũi tên của bạn

$$
a_1 = {{ plane.a1 | tex }} \qquad a_2 = {{ plane.a2 | tex }}
$$

![$a_1$ (xanh lam) và $a_2$ (cam) của bạn.](figure:your_plane)

## Cần nộp

- $q_1$: $x$ của nó ở ô trên, $y$ của nó ở ô dưới.
- $u_2$, phần còn lại của $a_2$ sau bước 2.
- $q_2$.

Cả ba phải chính xác. Mỗi thành phần là một số nguyên hoặc một phân số. Hãy gõ phân số đúng như nó là, ví dụ `5/11`.

## Ghi chú

- Hãy làm các bước theo thứ tự này. Bước 2 dùng $q_1$, vectơ có độ dài 1, chứ không dùng $a_1$.
- Bạn có thể kiểm tra một khung trước khi nộp: $q_1 \cdot q_1 = 1$, $q_2 \cdot q_2 = 1$ và $q_1 \cdot q_2 = 0$.
