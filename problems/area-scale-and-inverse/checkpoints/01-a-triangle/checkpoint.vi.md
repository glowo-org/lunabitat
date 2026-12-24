---
title: Một phép biến dạng và một tam giác
label_det: "Định thức của $A = {{ warp.A | tex }}$"
label_area: "Diện tích có dấu của tam giác $AP$, $AQ$, $AR$, các đỉnh lấy theo đúng thứ tự này, với $P = ({{ warp.P | join(', ') }})$, $Q = ({{ warp.Q | join(', ') }})$ và $R = ({{ warp.R | join(', ') }})$: dương nếu ba đỉnh đó đi ngược chiều kim đồng hồ trên giấy kẻ ô ($y$ hướng lên), âm nếu chúng đi theo chiều kim đồng hồ"
---
Một phép biến dạng ảnh (warp) có thể làm mọi thứ to ra, và có thể lật chúng như trong gương. Nếu phép biến dạng là một ma trận, chỉ một con số cho bạn biết cả hai điều: to ra bao nhiêu lần, và có bị lật hay không.

Ma trận $A$ đưa $e_1 = (1, 0)$ tới cột thứ nhất của nó, và $e_2 = (0, 1)$ tới cột thứ hai. Vậy nó biến ô vuông đơn vị thành hình bình hành dựng trên hai cột. Diện tích có dấu của hình bình hành đó, tức tích có hướng của cột thứ nhất với cột thứ hai, là **định thức (determinant)** của $A$:

$$
A = \begin{bmatrix} a & b \\ c & d \end{bmatrix} \qquad \det A = (a, c) \times (b, d) = a\,d - b\,c
$$

![Trái: ô vuông đơn vị. Giữa: hình bình hành dựng trên $a_1 = (3, 1)$ và $a_2 = (1, 2)$, với $\det A = 3 \cdot 2 - 1 \cdot 1 = 5$. Phải: vẫn hai cột đó, nhưng đổi thứ tự.](figure:square_to_parallelogram)

Định thức dương khi chiều quay từ cột thứ nhất sang cột thứ hai ngược chiều kim đồng hồ ($y$ hướng lên), và âm khi chiều quay đó theo chiều kim đồng hồ: khi ấy ánh xạ lật mặt phẳng, như một tấm gương.

Ma trận tác động lên mọi phần của mặt phẳng như nhau. Vì thế định thức là **hệ số nhân vào mọi diện tích**, không chỉ diện tích của ô vuông đơn vị:

$$
\text{diện tích có dấu của hình sau} = \det A \cdot \text{diện tích có dấu của hình trước}
$$

Với một tam giác $X$, $Y$, $Z$, các đỉnh lấy theo đúng thứ tự này, diện tích có dấu là

$$
\tfrac{1}{2}\,(Y - X) \times (Z - X)
$$

Nó dương khi bạn đi vòng qua $X$, $Y$, $Z$ ngược chiều kim đồng hồ ($y$ hướng lên), và âm khi bạn đi vòng theo chiều kim đồng hồ.

## Phép biến dạng của bạn

$$
A = {{ warp.A | tex }}
$$

Trên một tờ giấy kẻ ô, với $x$ hướng sang phải và $y$ **hướng lên**, một tam giác có các đỉnh

$$
P = ({{ warp.P | join(", ") }}) \qquad Q = ({{ warp.Q | join(", ") }}) \qquad R = ({{ warp.R | join(", ") }})
$$

![Trái: tam giác của bạn, với các mũi tên theo thứ tự $P$, $Q$, $R$. Phải: hai cột của $A$.](figure:your_triangle)

Phép biến dạng đưa ba đỉnh tới $AP$, $AQ$ và $AR$, ba đỉnh của một tam giác khác.

## Cần nộp

- Định thức của $A$.
- Diện tích có dấu của tam giác $AP$, $AQ$, $AR$, với các đỉnh theo đúng thứ tự này. Dấu cũng được chấm.
