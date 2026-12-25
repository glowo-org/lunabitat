---
title: Trước và sau khi chuẩn hoá
label_k_raw: "$\kappa$ của ma trận thô, với các hàng $(x_i,\ 1)$ cho $x = {{ xs | join(',\\ ') }}$: một số thập phân có ít nhất sáu chữ số, hoặc một biểu thức có `sqrt(...)`"
label_k_centred: "$\kappa$ khi chỉ dời tâm: ma trận với các hàng $(x_i - t,\ 1)$"
label_xn: "Các số đã chuẩn hoá $x_i' = (x_i - t) / s$, với $s$ đưa $\kappa$ về đúng 1: $x_1'$ ở ô trên cùng, rồi $x_2'$, rồi $x_3'$"
---
Một cạnh (edge) chạy qua một bức ảnh, và một bộ phát hiện (detector) tìm được ba điểm của nó:

$$
P_1 = {{ k3.points[0] }} \qquad P_2 = {{ k3.points[1] }} \qquad P_3 = {{ k3.points[2] }}
$$

$x$ đếm số điểm ảnh sang phải và $y$ đếm số điểm ảnh **xuống dưới**, đều tính từ góc trên bên trái của ảnh.

![Trái: cả bức ảnh, rộng {{ k3.width }} điểm ảnh và cao {{ k3.height }}, với ba điểm của bạn nằm trong hình vuông nhỏ. Phải: hình vuông đó được phóng to, mỗi điểm là một ô đậm.](figure:edge_points)

Bạn muốn tìm đường thẳng $y = m x + q$ khớp với chúng nhất. Mỗi điểm cho một phương trình, $m x_i + q = y_i$, giống như mỗi máy ảnh đã cho một phương trình ở các bước trước:

$$
\begin{bmatrix} x_1 & 1 \\ x_2 & 1 \\ x_3 & 1 \end{bmatrix} \begin{bmatrix} m \\ q \end{bmatrix} = \begin{bmatrix} y_1 \\ y_2 \\ y_3 \end{bmatrix}
$$

Ma trận $A$ ở bên trái giờ có ba hàng, và bình phương tối thiểu (least squares) tìm ra $m$ và $q$. Các trị kỳ dị (singular value) của nó vẫn là căn bậc hai của các trị riêng (eigenvalue) của $A^\top A$, và số điều kiện (condition number) của nó vẫn là $\sigma_1 / \sigma_2$. Phép khớp đường thẳng coi sai số nằm ở các $y_i$: chúng đứng ở vế phải, đúng chỗ của các số đọc (reading) trước đây. Ma trận được tạo từ các $x_i$, và phép khớp coi các số này là chính xác.

Code cẩn thận không giải với những con số này. Trước hết nó **chuẩn hoá (normalise)** các $x_i$: nó mô tả vẫn ba điểm đó bằng những con số khác.

1. **Dời tâm (centre)**: lấy mỗi $x_i$ trừ đi trung bình $t$ của cả ba.
2. **Co giãn (scale)**: chia phần còn lại cho một số $s > 0$.

Các số mới là $x_i' = (x_i - t) / s$, và ma trận có các hàng $(x_i',\ 1)$.

## Cần nộp

- $\kappa$ của ma trận thô, với các hàng $(x_i,\ 1)$. Nó lớn và không phải là số tròn: gõ một số thập phân có ít nhất sáu chữ số, hoặc một biểu thức có `sqrt(...)`. Một trong hai trị riêng rất nhỏ. Nếu máy tính cầm tay của bạn hiện 0 cho nó, tức là máy đã hết chữ số: hãy tìm nó bằng cách khác.
- $\kappa$ khi chỉ dời tâm, tức là với $s = 1$.
- Ba số đã chuẩn hoá $x_1'$, $x_2'$, $x_3'$, với $s$ đưa $\kappa$ về đúng 1. Chúng có căn bậc hai: gõ như `-2/sqrt(11/3)`.

<!-- hints -->
Hai trị riêng nhân lại bằng gì?

<!-- hint -->
Dời tâm xong, mỗi cột dài bao nhiêu?
<!-- /hints -->
