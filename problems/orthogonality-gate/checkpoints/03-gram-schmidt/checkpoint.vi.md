---
title: "Gram–Schmidt: một phép quay từ hai cạnh thô"
label_R: "Phép quay $R$ có các cột $q_1$, $q_2$ và $q_1 \times q_2$, trong đó quá trình Gram–Schmidt tạo ra $q_1$ và $q_2$ từ $a_1 = {{ a1 | tex }}$ và $a_2 = {{ a2 | tex }}$, theo đúng thứ tự này: ba hàng, mỗi hàng ba ô, từng phần tử như khi bạn viết trên giấy, phân số thì gõ đúng như nó, ví dụ 5/11"
label_T: "Ma trận $T$ với $A = QT$, trong đó $A$ có các cột $a_1$, $a_2$ và $Q$ có các cột $q_1$, $q_2$: tam giác trên với đường chéo dương, hai hàng, mỗi hàng hai ô, điền cả số 0"
---
Bây giờ là tấm đánh dấu (marker) trong không gian. Từ các đỉnh của tấm đánh dấu trong ảnh và thông số hiệu chuẩn (calibration) của máy ảnh, một chương trình đã tính ra hai vectơ của không gian: $a_1$ hướng dọc theo cạnh thứ nhất của tấm đánh dấu, và $a_2$ dọc theo cạnh thứ hai. Chúng được viết trong toạ độ máy ảnh.

$$
a_1 = {{ a1 | tex }} \qquad a_2 = {{ a2 | tex }}
$$

![$a_1$ (xanh lam) và $a_2$ (cam) của bạn, cùng với các trục của máy ảnh: $x$ sang phải, $y$ xuống dưới, $z$ về phía trước. Một đường nét đứt nối đầu mũi tên với mặt phẳng $y = 0$, tức độ cao của máy ảnh, khi đầu mũi tên không nằm trên mặt phẳng đó.](figure:your_edges)

Tấm đánh dấu là một hình vuông. Vậy hai vectơ phải có cùng độ dài và vuông góc với nhau. Chúng lại không như thế, vì các đỉnh được đo bằng những điểm ảnh có nhiễu. Nhiễu thật thì nhỏ. Nhiễu của bạn lớn, để các con số vẫn là số nguyên.

## Quy ước

**Phép quay của tấm đánh dấu** là ma trận

$$
R = \begin{bmatrix} q_1 & q_2 & q_1 \times q_2 \end{bmatrix}
$$

trong đó quá trình Gram–Schmidt (Gram–Schmidt process) tạo ra $q_1$ và $q_2$ từ $a_1$ và $a_2$, theo đúng thứ tự này: $q_1$ giữ hướng của $a_1$.

Cũng quá trình đó viết hai vectơ thô thành một tích,

$$
A = Q\,T \qquad A = \begin{bmatrix} a_1 & a_2 \end{bmatrix} \qquad Q = \begin{bmatrix} q_1 & q_2 \end{bmatrix}
$$

với $T$ là ma trận tam giác trên (upper triangular): bên dưới đường chéo là số 0, và trên đường chéo là các số dương.

## Cần nộp

- $R$: ba hàng, mỗi hàng ba ô, từng phần tử như khi bạn viết trên giấy.
- $T$: hai hàng, mỗi hàng hai ô. Điền đủ mọi ô, cả số 0.

Cả hai phải chính xác. Mỗi phần tử của $R$ là một phân số; hãy gõ đúng như nó, ví dụ `5/11`.
