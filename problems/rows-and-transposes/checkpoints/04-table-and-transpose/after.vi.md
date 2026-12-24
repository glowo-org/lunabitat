## Mỗi cột với mỗi cột

$$
D^\top D = {{ Dt | tex }} {{ D | tex }} = {{ G | tex }}
$$

Các hàng của $D^\top$ là các cột của $D$. Vậy mỗi phần tử của $D^\top D$ là một cột của $D$ nhân vô hướng với một cột của $D$.

![Hàng 1 của $D^\top$ là $d_1$ (xanh dương), và nó gặp cột 2 của $D$, tức là $d_2$ (cam).](figure:gram_product)

$$
D^\top D = \begin{bmatrix} d_1 \cdot d_1 & d_1 \cdot d_2 \\ d_2 \cdot d_1 & d_2 \cdot d_2 \end{bmatrix}
$$

Trên đường chéo là bình phương độ dài của hai cột, ${{ G[0][0] }}$ và ${{ G[1][1] }}$. Ngoài đường chéo là tích vô hướng (dot product) của chúng, ${{ G[0][1] }}$, xuất hiện hai lần, vì $d_1 \cdot d_2 = d_2 \cdot d_1$.

Một ma trận bằng chuyển vị (transpose) của chính nó, như ma trận này, được gọi là **đối xứng (symmetric)**. $D^\top D$ đối xứng với mọi bảng $D$, theo quy tắc của checkpoint 2:

$$
(D^\top D)^\top = D^\top (D^\top)^\top = D^\top D
$$

$D^\top D$ được gọi là **ma trận Gram (Gram matrix)** của các cột của $D$.

## Tích kia

Trong $D D^\top$, các hàng của $D$ gặp các hàng: nó so sánh các mẫu, và ở đây nó có ba hàng và ba cột. $D^\top D$ so sánh các đại lượng đo, và luôn là hai nhân hai dù bảng có bao nhiêu mẫu.

Thị giác máy tính dùng điều này: xếp gradient độ sáng $(I_x, I_y)$ của mọi điểm ảnh trong một cửa sổ nhỏ thành các hàng của một bảng $D$. Khi đó $D^\top D$ là **tensor cấu trúc (structure tensor)**, bốn con số mà *Harris Corner Response* dựa vào để phân biệt một góc (corner) với một cạnh (edge).

Khi không chắc `.T` đặt ở đâu, hãy hỏi hàng nào phải gặp cột nào.
