## Mỗi cột với mỗi cột

$$
D^\top D = {{ Dt | tex }} {{ D | tex }} = {{ G | tex }}
$$

$D^\top$ có hai hàng và ba cột, còn $D$ có ba hàng và hai cột, nên tích có hai hàng và hai cột. Hãy nhìn lưới: các hàng của $D^\top$ là các cột của $D$. Vậy mỗi phần tử là một cột của $D$ nhân vô hướng với một cột của $D$.

![$D^\top D$ trên lưới. Hàng 1 của $D^\top$ là $d_1$ (xanh lam), và nó gặp cột 2 của $D$, tức là $d_2$ (cam).](figure:gram_product)

Với $d_1 = ({{ d1 | join(", ") }})$ và $d_2 = ({{ d2 | join(", ") }})$, viết thành hàng cho gọn,

$$
D^\top D = \begin{bmatrix} d_1 \cdot d_1 & d_1 \cdot d_2 \\ d_2 \cdot d_1 & d_2 \cdot d_2 \end{bmatrix}
$$

Trên đường chéo là bình phương độ dài của hai cột, ${{ G[0][0] }}$ và ${{ G[1][1] }}$. Ngoài đường chéo là tích vô hướng của chúng, ${{ G[0][1] }}$. Hãy coi hai cột là hai mũi tên trong không gian: $D^\top D$ biết mỗi mũi tên dài bao nhiêu và hai mũi tên lệch hướng nhau bao nhiêu.

![Hai cột $d_1$ và $d_2$ của bạn, vẽ thành mũi tên trong không gian, cùng góc giữa chúng.](figure:columns_in_space)

Tích vô hướng xuất hiện hai lần, vì $d_1 \cdot d_2 = d_2 \cdot d_1$. Vậy $D^\top D$ đối xứng. Quy tắc của checkpoint 2 nói được điều này mà không cần con số nào:

$$
(D^\top D)^\top = D^\top (D^\top)^\top = D^\top D
$$

Một ma trận chứa mọi tích vô hướng giữa một tập vectơ được gọi là **ma trận Gram (Gram matrix)** của chúng. $D^\top D$ là ma trận Gram của các cột của $D$, và nó đối xứng với mọi bảng $D$.

## Tích kia

$D D^\top$ cũng tồn tại, và nó có ba hàng và ba cột:

$$
D\,D^\top = {{ DDt | tex }}
$$

Ở đây mỗi hàng của $D$ gặp mỗi hàng: đó là ma trận Gram của ba mẫu. Cả hai tích đều đối xứng, nhưng chúng là hai ma trận khác nhau. $D^\top D$ so sánh các đại lượng đo, và luôn là hai nhân hai dù bảng có bao nhiêu mẫu. $D D^\top$ so sánh các mẫu, và lớn lên theo bảng. Nếu $D$ vuông thì hai tích có cùng kích thước, và một lần nữa không có gì cảnh báo bạn.

## $D^\top D$ dùng để làm gì

Dùng quy tắc của checkpoint 3, với $D$ là ma trận đổi bên:

$$
(Du) \cdot (Dv) = u \cdot (D^\top D\,v)
$$

Vậy $D^\top D$ biết mọi tích vô hướng mà $D$ sẽ tạo ra, trước khi bạn áp dụng $D$. Với $v = u$, nó biết mọi độ dài:

$$
\lVert Du \rVert^2 = u \cdot (D^\top D\,u)
$$

Thử với $u = ({{ u | join(", ") }})$. Đường dài: $Du = ({{ Du | join(", ") }})$, và bình phương độ dài của nó là ${{ norm2_by_Du }} = {{ norm2 }}$. Đường ngắn: $D^\top D\,u = ({{ Gu | join(", ") }})$, và $u \cdot (D^\top D\,u) = {{ norm2_by_G }} = {{ norm2 }}$. Bạn không cần đến bảng: bốn số của $D^\top D$ đã làm thay việc của nó. Bốn số cũng làm được như vậy cho một bảng một nghìn hàng.

<!-- page -->

## Thị giác máy tính gặp phép chuyển vị ở đâu

**Một loạt điểm.** Một đám mây điểm (point cloud) trong numpy là một bảng mỗi hàng một điểm, còn một phép quay $R$ được viết cho cột. *Pinhole Camera Projection* nói điều này trong phần ghi chú: $RX$ cho mọi điểm cùng lúc là `points @ R.T`. Đó là checkpoint 1. Dòng `points @ R` cũng chạy được, vì $R$ vuông, và kết quả thì nguy hiểm: chuyển vị của một phép quay là phép quay cùng góc theo chiều ngược lại, như một khối bài sau sẽ cho thấy. Các điểm ra trông được quay gọn gàng, nhưng quay ngược chiều.

**Chuỗi ánh xạ.** Với điểm dạng hàng, một chuỗi đọc từ trái sang phải: `points @ B.T @ A.T` cho "trước $B$, rồi $A$". Ma trận làm cả hai việc là `(A @ B).T`. Đó là checkpoint 2.

**Hai góc nhìn.** Ma trận cơ bản đáp lại một điểm của ảnh này bằng một đường thẳng của ảnh kia: $F x$ trong ảnh thứ hai, $F^\top x'$ trong ảnh thứ nhất. Đó là checkpoint 3.

**Góc (corner).** Tại mỗi điểm ảnh, ảnh có một gradient $(I_x, I_y)$: độ sáng thay đổi nhanh thế nào sang phải và xuống dưới. Lấy một cửa sổ nhỏ, và xếp gradient của các điểm ảnh trong đó thành các hàng của một bảng $D$, mỗi điểm ảnh một hàng. Khi đó

$$
D^\top D = \begin{bmatrix} \sum I_x^2 & \sum I_x I_y \\ \sum I_x I_y & \sum I_y^2 \end{bmatrix}
$$

với các tổng chạy trên cửa sổ. Đây là **tenxơ cấu trúc (structure tensor)** của *Harris Corner Response* và *Lucas–Kanade Flow*. Ba tổng mà các bài đó cộng dồn là các phần tử của một ma trận Gram: hai trên đường chéo, và một xuất hiện hai lần.

Và $\lVert Du \rVert^2 = u \cdot (D^\top D\,u)$ chính là thứ nó dùng tới. Khi cửa sổ trượt một bước nhỏ $u$, $Du$ liệt kê, theo từng điểm ảnh, độ sáng thay đổi khoảng bao nhiêu. Vậy $\lVert Du \rVert^2$ đo cửa sổ trông khác đi bao nhiêu sau bước đó. Ở một góc, số này lớn dù bạn bước theo hướng nào. Dọc một cạnh có một hướng $u$ làm nó gần bằng 0. Bộ dò đọc được điều này từ hai hàng và hai cột, dù cửa sổ lớn đến đâu.

**Bình phương tối thiểu (least squares).** Cũng tích $A^\top A$ đó là trái tim của việc khớp một đường thẳng hay một mô hình với nhiều số đo hơn số ẩn. Một khối bài sau nói về nó.

## Một dòng cần nhớ

$$
(Ax) \cdot y = x \cdot (A^\top y)
$$

Phép chuyển vị đưa một ma trận băng qua một tích vô hướng. Nhờ nó, điểm dạng hàng nhận $A^\top$ ở bên phải, chuyển vị của một tích đảo ngược thứ tự, đường thẳng của ảnh kia là $F^\top x'$, và $A^\top A$ chứa các tích vô hướng sau khi áp dụng $A$.
