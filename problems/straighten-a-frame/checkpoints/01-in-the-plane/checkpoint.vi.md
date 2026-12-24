---
title: Trước hết, trong mặt phẳng
label_q1: "$q_1$, vectơ độ dài 1 dọc theo $a_1 = {{ plane.a1 | tex }}$: $x$ của nó ở ô trên, $y$ của nó ở ô dưới"
label_u2: "$u_2$, phần còn lại của $a_2 = {{ plane.a2 | tex }}$ khi bỏ đi phần của nó dọc theo $q_1$: $x$ của nó ở ô trên, $y$ của nó ở ô dưới"
label_q2: "$q_2$, vectơ độ dài 1 dọc theo $u_2$: $x$ của nó ở ô trên, $y$ của nó ở ô dưới"
---
Trong mặt phẳng, quy trình diễn ra giống hệt như trong không gian, mà bạn lại vẽ được từng bước. Vì thế ta bắt đầu ở đây.

Bạn có hai mũi tên, $a_1$ và $a_2$. Quy trình dựng từ chúng một **khung (frame)**: hai mũi tên $q_1$ và $q_2$ dài 1, vuông góc với nhau. Có rất nhiều khung như vậy. Quy trình tin $a_1$ nhất: $q_1$ giữ nguyên hướng của $a_1$.

## Ba bước

**Bước 1: đưa mũi tên thứ nhất về độ dài 1.**

$$
q_1 = \frac{a_1}{\lVert a_1 \rVert}
$$

**Bước 2: bỏ đi hình chiếu của mũi tên thứ hai lên $q_1$**, tức là phần của nó dọc theo $q_1$. Phần còn lại, $u_2$, vuông góc với $q_1$.

$$
u_2 = a_2 - (q_1 \cdot a_2)\, q_1
$$

**Bước 3: đưa phần còn lại về độ dài 1.**

$$
q_2 = \frac{u_2}{\lVert u_2 \rVert}
$$

![Một ví dụ: $a_1 = (2, 0)$ và $a_2 = (3, 2)$. Hình chiếu của $a_2$ lên $q_1$ là $(3, 0)$ (tím), và phần còn lại là $u_2 = (0, 2)$ (xanh lá).](figure:three_moves)

Ba bước này chính là quy trình Gram–Schmidt cho hai vectơ.

## Hai mũi tên của bạn

$$
a_1 = {{ plane.a1 | tex }} \qquad a_2 = {{ plane.a2 | tex }}
$$

![$a_1$ (xanh dương) và $a_2$ (cam) của bạn.](figure:your_plane)

## Cần nộp

- $q_1$: $x$ ở ô trên, $y$ ở ô dưới.
- $u_2$, phần còn lại của $a_2$ sau bước 2.
- $q_2$.

Cả ba phải chính xác.

## Ghi chú

- Bước 2 dùng $q_1$, vectơ có độ dài 1, chứ không dùng $a_1$.
- Bạn có thể kiểm tra khung trước khi nộp: $q_1 \cdot q_1 = 1$, $q_2 \cdot q_2 = 1$ và $q_1 \cdot q_2 = 0$.
