---
title: Hai vectơ, một phép quay
label_R: "Ma trận quay $R$ có các cột $q_1$, $q_2$ và $q_1 \times q_2$, tạo từ $a_1 = {{ space.a1 | tex }}$ và $a_2 = {{ space.a2 | tex }}$: ba hàng, mỗi hàng ba ô, từng phần tử như khi bạn viết trên giấy, phân số gõ đúng như nó là, ví dụ 5/11"
---
## Sáu con số

Lớp cuối của một mạng ước lượng tư thế (pose network) vừa đưa ra sáu con số. Ba số đầu là mũi tên $a_1$, và ba số sau là mũi tên $a_2$:

$$
a_1 = {{ space.a1 | tex }} \qquad a_2 = {{ space.a2 | tex }}
$$

![$a_1$ (xanh lam) và $a_2$ (cam) của bạn trong không gian. Các đường nét đứt nối mỗi đầu mũi tên với sàn, tức mặt phẳng $z = 0$, thẳng phía trên hoặc phía dưới nó.](figure:your_six)

Không ai bảo mạng rằng đây phải là các vectơ đơn vị vuông góc với nhau, và chúng không phải vậy. Việc của bạn là bước cuối cùng, bước không có trọng số nào để học: nó biến sáu con số thành một phép quay.

## Hai cột từ ba bước

Ba bước trong mặt phẳng chỉ dùng tích vô hướng (dot product) và độ dài, và chúng dùng được trong không gian cũng như trong mặt phẳng:

$$
q_1 = \frac{a_1}{\lVert a_1 \rVert} \qquad u_2 = a_2 - (q_1 \cdot a_2)\, q_1 \qquad q_2 = \frac{u_2}{\lVert u_2 \rVert}
$$

Chúng cho hai mũi tên dài 1, vuông góc với nhau. Cả hai nằm trong mặt phẳng của $a_1$ và $a_2$.

## Cột thứ ba

Một phép quay (rotation) của không gian có ba cột. Cột thứ ba phải dài 1 và vuông góc với hai cột đầu. *The Transpose Leads Back* đã thấy rằng chỉ có hai mũi tên làm được vậy, một $v$ nào đó và mũi tên ngược với nó $-v$, và rằng một phép quay lấy tích có hướng (cross product) của hai cột đầu, theo đúng thứ tự đó:

$$
R = \begin{bmatrix} q_1 & q_2 & q_1 \times q_2 \end{bmatrix}
$$

Tích có hướng của hai vectơ đơn vị vuông góc với nhau đã dài 1 sẵn, nên không còn gì phải đưa về độ dài 1.

## Cần nộp

Ma trận $R$: ba hàng, mỗi hàng ba ô, từng phần tử như khi bạn viết trên giấy. Các cột là $q_1$, $q_2$ và $q_1 \times q_2$, từ trái sang phải.

Mọi phần tử phải chính xác. Mỗi phần tử là một phân số; hãy gõ đúng như nó là, ví dụ `5/11`.

## Ghi chú

- $q_2$ đến từ $u_2$, và $u_2$ đến từ $q_1$. Chỉ biến $a_2$ thành vectơ đơn vị thì chưa đủ: nó vẫn chưa vuông góc với $q_1$.
- Bạn có thể thử ma trận của mình trước khi nộp, bằng $R^\top R = I$: mỗi cột dài 1, và hai cột bất kỳ có tích vô hướng bằng 0.
