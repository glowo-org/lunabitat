---
title: Một vectơ thứ ba
label_col: "Cột thứ ba của $T$, cho $a_3 = {{ space.a3 | tex }}$: từ trên xuống dưới là $q_1 \cdot a_3$, $q_2 \cdot a_3$, và độ dài của phần còn lại của $a_3$"
label_q3: "$q_3$, vectơ thứ ba mà Gram–Schmidt tạo từ $a_1$, $a_2$, $a_3$: ba phần tử của nó từ trên xuống dưới, phân số thì gõ nguyên dạng, ví dụ 5/11"
---
Có những mạng ước lượng tư thế (pose network) đưa ra chín con số: cả một ma trận ba cột. Giả sử mạng của bạn cũng vậy. Hai cột đầu là $a_1$ và $a_2$ của bạn, còn cột thứ ba là

$$
a_3 = {{ space.a3 | tex }}
$$

![$a_1$, $a_2$ của bạn và mũi tên thứ ba $a_3$ (xanh mòng két). Mảng xám là một mảnh của mặt phẳng chứa $a_1$ và $a_2$.](figure:your_third)

Giờ thì Gram–Schmidt cũng tạo được cột thứ ba.

## Vẫn các bước đó

Mũi tên mới nào cũng được xử lý như nhau. Bỏ đi hình chiếu của nó lên từng $q$ đã có, rồi đưa phần còn lại về độ dài 1:

$$
u_3 = a_3 - (q_1 \cdot a_3)\, q_1 - (q_2 \cdot a_3)\, q_2 \qquad q_3 = \frac{u_3}{\lVert u_3 \rVert}
$$

Đọc ngược lại, ta viết được $a_3$ theo khung:

$$
a_3 = (q_1 \cdot a_3)\, q_1 + (q_2 \cdot a_3)\, q_2 + \lVert u_3 \rVert\, q_3
$$

Ba con số ở đây là cột thứ ba của $T$, và giờ $T$ có ba hàng, ba cột.

## Khung bạn đã có

$$
q_1 = {{ k2.q1 | tex }} \qquad q_2 = {{ k2.q2 | tex }}
$$

## Cần nộp

- Cột thứ ba của $T$, từ trên xuống dưới: $q_1 \cdot a_3$, $q_2 \cdot a_3$, và độ dài của $u_3$.
- $q_3$, đúng như các bước trên tạo ra: ba phần tử của nó từ trên xuống dưới.

Cả hai phải chính xác.

## Ghi chú

Hình chiếu thứ hai là hình chiếu lên $q_2$, không phải lên $a_2$: $a_2$ không vuông góc với $q_1$, nên hai hình chiếu sẽ chồng lấn nhau.
