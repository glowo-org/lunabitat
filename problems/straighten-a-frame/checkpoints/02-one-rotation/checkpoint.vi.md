---
title: Hai vectơ, một phép quay
label_R: "Ma trận quay $R$ có các cột $q_1$, $q_2$ và $q_1 \times q_2$, tạo từ $a_1 = {{ space.a1 | tex }}$ và $a_2 = {{ space.a2 | tex }}$: ba hàng, mỗi hàng ba ô, từng phần tử như khi bạn viết trên giấy, phân số thì gõ nguyên dạng, ví dụ 5/11"
---
Lớp cuối của một mạng ước lượng tư thế (pose network) vừa đưa ra sáu con số. Ba số đầu là mũi tên $a_1$, ba số sau là mũi tên $a_2$:

$$
a_1 = {{ space.a1 | tex }} \qquad a_2 = {{ space.a2 | tex }}
$$

![$a_1$ (xanh dương) và $a_2$ (cam) của bạn trong không gian. Các đường nét đứt nối đầu mỗi mũi tên với sàn, tức mặt phẳng $z = 0$.](figure:your_six)

Việc của bạn là bước cuối cùng: biến sáu con số này thành một phép quay (rotation).

## Ba cột

Ba bước chỉ dùng tích vô hướng (dot product) và độ dài, nên trong không gian chúng vẫn dùng được như trong mặt phẳng. Chúng cho $q_1$ và $q_2$, tức hai cột đầu.

Cột thứ ba phải dài 1 và vuông góc với cả hai cột đầu. Chỉ có hai mũi tên như vậy, ngược hướng nhau. Phép quay lấy tích có hướng (cross product) của hai cột đầu, theo đúng thứ tự đó:

$$
R = \begin{bmatrix} q_1 & q_2 & q_1 \times q_2 \end{bmatrix}
$$

## Cần nộp

Ma trận $R$: ba hàng, mỗi hàng ba ô, từng phần tử như khi bạn viết trên giấy. Mọi phần tử phải chính xác, và phần tử nào cũng là một phân số.

## Ghi chú

- Chỉ đưa $a_2$ về độ dài 1 thì chưa đủ: nó vẫn chưa vuông góc với $q_1$.
- Bạn có thể kiểm tra ma trận của mình trước khi nộp, bằng phép thử $R^\top R = I$.
