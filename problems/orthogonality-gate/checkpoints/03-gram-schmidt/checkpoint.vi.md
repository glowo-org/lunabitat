---
title: "Gram–Schmidt: một phép quay từ hai cạnh thô"
label_R: "Phép quay $R$ có các cột $q_1$, $q_2$ và $q_1 \times q_2$, trong đó quy trình Gram–Schmidt tạo ra $q_1$ và $q_2$ từ $a_1 = {{ a1 | tex }}$ và $a_2 = {{ a2 | tex }}$, theo đúng thứ tự này: ba hàng, mỗi hàng ba ô, từng phần tử như khi bạn viết trên giấy, phân số thì gõ nguyên dạng, ví dụ 5/11"
label_T: "Ma trận $T$ với $A = QT$, trong đó $A$ có các cột $a_1$, $a_2$ và $Q$ có các cột $q_1$, $q_2$: tam giác trên với đường chéo dương, hai hàng, mỗi hàng hai ô, điền cả số 0"
---
Bây giờ là tấm đánh dấu (marker) trong không gian. Từ các đỉnh của nó trong ảnh và các thông số hiệu chuẩn (calibration) của máy ảnh, một chương trình đã tính ra hai vectơ trong toạ độ máy ảnh: $a_1$ hướng dọc theo cạnh thứ nhất của tấm đánh dấu, và $a_2$ dọc theo cạnh thứ hai.

$$
a_1 = {{ a1 | tex }} \qquad a_2 = {{ a2 | tex }}
$$

![$a_1$ (xanh dương) và $a_2$ (cam) của bạn, cùng các trục của máy ảnh. Đường nét đứt nối đầu mũi tên với mặt phẳng $y = 0$.](figure:your_edges)

Tấm đánh dấu là hình vuông, nên đáng lẽ hai vectơ phải dài bằng nhau và vuông góc với nhau. Chúng không được như vậy, vì phép đo các đỉnh có nhiễu. Nhiễu thật nhỏ hơn nhiều; ở đây nhiễu lớn để các con số vẫn là số nguyên.

Quy trình Gram–Schmidt (Gram–Schmidt process) tạo ra $q_1$ và $q_2$ từ $a_1$ và $a_2$, theo đúng thứ tự này: $q_1$ giữ hướng của $a_1$. **Phép quay của tấm đánh dấu** là ma trận

$$
R = \begin{bmatrix} q_1 & q_2 & q_1 \times q_2 \end{bmatrix}
$$

Cũng quy trình đó viết hai vectơ ban đầu thành một tích,

$$
A = Q\,T \qquad A = \begin{bmatrix} a_1 & a_2 \end{bmatrix} \qquad Q = \begin{bmatrix} q_1 & q_2 \end{bmatrix}
$$

trong đó $T$ là ma trận tam giác trên (upper triangular): bên dưới đường chéo là số 0, còn trên đường chéo là các số dương.

## Cần nộp

- $R$, từng phần tử như khi bạn viết trên giấy.
- $T$, cũng theo cách đó. Điền đủ mọi ô, cả số 0.
