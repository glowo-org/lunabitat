---
title: Một phép biến dạng và một tam giác
label_det: "Định thức của $A = {{ warp.A | tex }}$"
label_area: "Diện tích có dấu của tam giác $AP$, $AQ$, $AR$, các đỉnh lấy theo đúng thứ tự này, với $P = ({{ warp.P | join(', ') }})$, $Q = ({{ warp.Q | join(', ') }})$ và $R = ({{ warp.R | join(', ') }})$: dương nếu ba điểm ảnh đi ngược chiều kim đồng hồ trên giấy kẻ ô ($y$ hướng lên), âm nếu chúng đi theo chiều kim đồng hồ"
---
Một phép biến dạng ảnh (warp) di chuyển mọi điểm của bức ảnh. Vật nhỏ có thể hoá to, và chữ viết có thể bị lật như trong gương. Với một ánh xạ do ma trận thực hiện, chỉ một con số cho bạn biết cả hai điều: to lên bao nhiêu, và có bị lật hay không.

## Ma trận làm gì với ô vuông đơn vị

Bắt đầu với ô vuông đơn vị. Hai cạnh của nó là $e_1 = (1, 0)$ và $e_2 = (0, 1)$. Lấy một ma trận

$$
A = \begin{bmatrix} a & b \\ c & d \end{bmatrix}
$$

*Where the Basis Lands* đã cho thấy $A$ đưa $e_1$ tới cột thứ nhất $(a, c)$ của nó, và $e_2$ tới cột thứ hai $(b, d)$. Vậy $A$ biến ô vuông đơn vị thành hình bình hành dựng trên hai cột của nó.

![Trái: ô vuông đơn vị, diện tích 1. Giữa: hình bình hành dựng trên hai cột $a_1 = (3, 1)$ và $a_2 = (1, 2)$; mũi tên xám quay từ $a_1$ sang $a_2$ ngược chiều kim đồng hồ. Phải: cũng hai cột đó nhưng theo thứ tự ngược lại; giờ chiều quay là theo chiều kim đồng hồ.](figure:square_to_parallelogram)

Giờ hãy đo hình bình hành đó. *Normals, Areas and Lines Through Points* đã làm việc này bằng tích có hướng (cross product) trong mặt phẳng, $u \times v = u_x v_y - u_y v_x$. Độ lớn của nó là diện tích hình bình hành dựng trên $u$ và $v$. Dấu của nó cho biết bạn quay từ $u$ sang $v$ theo chiều nào: dương nếu ngược chiều kim đồng hồ, âm nếu theo chiều kim đồng hồ, trên giấy kẻ ô với $x$ hướng sang phải và $y$ hướng lên. Dùng hai cột của $A$, cột thứ nhất đứng trước:

$$
\det A = a\,d - b\,c
$$

Con số này là **định thức (determinant)** của $A$: diện tích có dấu (signed area) của hình bình hành mà $A$ tạo ra từ ô vuông đơn vị.

## Mọi hình, không chỉ ô vuông đơn vị

Ma trận đối xử với mọi phần của mặt phẳng như nhau: các đường kẻ vẫn thẳng, song song và cách đều nhau. Nên mỗi ô vuông nhỏ của lưới trở thành một bản sao của cùng một hình bình hành, mỗi bản sao ở chỗ riêng của nó.

![Trái: một hình tròn và các ô của lưới nằm trong nó. Phải: sau ma trận có các cột $(3, 1)$ và $(1, 2)$, mỗi ô là một bản sao của hình bình hành, còn hình tròn thành một hình elip.](figure:every_cell)

Hình nào cũng ghép từ những ô vuông nhỏ, nên diện tích của nó được nhân với cùng một con số:

$$
\text{diện tích có dấu của ảnh} = \det A \cdot \text{diện tích có dấu của hình}
$$

Định thức là **hệ số mà ánh xạ nhân vào diện tích**. Dấu của nó cho biết ánh xạ có lật mặt phẳng hay không. Với định thức dương, một đường viền đang đi ngược chiều kim đồng hồ vẫn đi ngược chiều kim đồng hồ. Với định thức âm, giờ nó đi theo chiều kim đồng hồ, như trong gương.

## Ví dụ

$$
\det \begin{bmatrix} 3 & 1 \\ 1 & 2 \end{bmatrix} = 3 \cdot 2 - 1 \cdot 1 = 5
$$

Ma trận này làm mọi diện tích to gấp 5 lần, và không lật hình. Đổi chỗ hai cột của nó thì bạn được $1 \cdot 1 - 3 \cdot 2 = -5$: vẫn hình bình hành đó, nhưng giờ ánh xạ lật hình.

## Diện tích có dấu của một tam giác

Một tam giác là nửa hình bình hành. Như trong *Normals, Areas and Lines Through Points*, diện tích có dấu của tam giác $X$, $Y$, $Z$, với các đỉnh lấy theo đúng thứ tự này, bằng nửa tích có hướng của hai cạnh xuất phát từ $X$:

$$
\tfrac{1}{2}\,(Y - X) \times (Z - X)
$$

Nó dương khi bạn đi vòng qua $X$, $Y$, $Z$ ngược chiều kim đồng hồ, và âm khi bạn đi vòng theo chiều kim đồng hồ ($y$ hướng lên).

![Cùng một tam giác, $X = (1, 1)$, $Y = (5, 2)$, $Z = (2, 4)$, với các đỉnh theo hai thứ tự. Mũi tên trên các cạnh cho biết thứ tự. Xanh dương: diện tích dương. Đỏ: diện tích âm.](figure:signed_triangle)

Với tam giác bên trái, $(Y - X) \times (Z - X) = (4, 1) \times (1, 3) = 4 \cdot 3 - 1 \cdot 1 = 11$, nên diện tích có dấu của nó là $\tfrac{11}{2}$. Theo thứ tự $X$, $Z$, $Y$ thì nó là $-\tfrac{11}{2}$.

## Nhiệm vụ

Một phép biến dạng có ma trận

$$
A = {{ warp.A | tex }}
$$

Trên một tờ giấy kẻ ô, với $x$ hướng sang phải và $y$ **hướng lên**, một tam giác có các đỉnh

$$
P = ({{ warp.P | join(", ") }}) \qquad Q = ({{ warp.Q | join(", ") }}) \qquad R = ({{ warp.R | join(", ") }})
$$

![Trái: tam giác của bạn, với các mũi tên theo thứ tự $P$, $Q$, $R$. Phải: hai cột của $A$.](figure:your_triangle)

Phép biến dạng đưa các đỉnh tới $AP$, $AQ$ và $AR$, các đỉnh của một tam giác khác.

## Cần nộp

- Định thức của $A$.
- Diện tích có dấu của tam giác $AP$, $AQ$, $AR$, với các đỉnh theo đúng thứ tự này. Dấu là quan trọng.
