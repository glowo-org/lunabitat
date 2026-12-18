---
title: Một vectơ thứ ba
label_col: "Cột thứ ba của $T$, cho $a_3 = {{ space.a3 | tex }}$: từ trên xuống dưới là $q_1 \cdot a_3$, $q_2 \cdot a_3$, và độ dài của phần còn lại của $a_3$"
label_q3: "$q_3$, vectơ thứ ba mà Gram–Schmidt tạo từ $a_1$, $a_2$, $a_3$: ba phần tử của nó từ trên xuống dưới, phân số gõ đúng như nó là, ví dụ 5/11"
---
## Chín con số thay vì sáu

Có những mạng ước lượng tư thế (pose network) đưa ra chín con số: cả một ma trận ba cột. Giả sử mạng của bạn làm vậy: hai cột đầu của nó là $a_1$ và $a_2$ của bạn, và cột thứ ba của nó là

$$
a_3 = {{ space.a3 | tex }}
$$

![$a_1$, $a_2$ của bạn và mũi tên thứ ba $a_3$ (xanh mòng két). Mảng xám là một mẩu của mặt phẳng chứa $a_1$ và $a_2$.](figure:your_third)

Bây giờ có một mũi tên thứ ba để dùng, và Gram–Schmidt có thể tạo một cột thứ ba từ nó.

## Các bước tiếp tục

Mỗi mũi tên mới được xử lý theo cùng một cách. Nó mất phần của nó dọc theo mỗi $q$ đã có, và phần còn lại được đưa về độ dài 1:

$$
u_3 = a_3 - (q_1 \cdot a_3)\, q_1 - (q_2 \cdot a_3)\, q_2 \qquad q_3 = \frac{u_3}{\lVert u_3 \rVert}
$$

Lần này bỏ đi hai phần, một cho $q_1$ và một cho $q_2$. Cả hai đều là phần dọc theo vectơ đơn vị, nên một lần nữa không phải chia gì. Gộp lại, chúng là phần của $a_3$ nằm trong mặt phẳng của $q_1$ và $q_2$. Phần còn lại, $u_3$, vuông góc với mặt phẳng đó.

Hãy đọc các bước này theo chiều ngược, như bạn đã làm với $T$:

$$
a_3 = (q_1 \cdot a_3)\, q_1 + (q_2 \cdot a_3)\, q_2 + \lVert u_3 \rVert\, q_3
$$

Đây là công thức pha của $a_3$ trong khung. Ba số của nó là cột thứ ba cho $T$, và bây giờ $T$ có ba hàng và ba cột.

## Nhiệm vụ

Bạn đã biết $q_1$ và $q_2$ từ phép quay của mình:

$$
q_1 = {{ k2.q1 | tex }} \qquad q_2 = {{ k2.q2 | tex }}
$$

1. Tìm cột thứ ba của $T$.
2. Tìm $q_3$, như các bước ở trên tạo ra nó.

## Cần nộp

- Cột thứ ba của $T$, từ trên xuống dưới: $q_1 \cdot a_3$, $q_2 \cdot a_3$, và độ dài của $u_3$.
- $q_3$: ba phần tử của nó từ trên xuống dưới. Hãy gõ phân số đúng như nó là, ví dụ `5/11`.

Cả hai phải chính xác.

## Ghi chú

Phần thứ hai được lấy dọc theo $q_2$, không phải dọc theo $a_2$: $a_2$ không vuông góc với $q_1$, và hai phần sẽ chồng lên nhau.
