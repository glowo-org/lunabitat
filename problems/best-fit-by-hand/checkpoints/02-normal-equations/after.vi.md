## Hệ phương trình chuẩn của bạn

Bốn điểm của bạn cho

$$
A = {{ line.A | tex }} \qquad b = {{ ys | tex }}
$$

và hai vế của hệ phương trình chuẩn (normal equations) là

$$
A^\top A = {{ line.N | tex }} \qquad A^\top b = {{ line.r | tex }}
$$

![$A$ của bạn và $A^\top A$ của bạn. Mỗi ô của $A^\top A$ là tích vô hướng của hai cột của $A$: cột $x$ với chính nó (xanh dương), cột số 1 với chính nó (cam), và cột này với cột kia (tím).](figure:normal_cells)

## Mỗi con số từ đâu ra

- **Góc trên bên trái:** cột $x$ với chính nó, ${{ line.sxx_work }} = {{ line.sxx }}$. Đó là tổng các $x_i^2$.
- **Hai ô tím:** cột $x$ với cột số 1. Các số 1 chỉ cộng các $x_i$ lại: ${{ line.sx_work }} = {{ line.sx }}$. Cả hai ô đều chứa số này, vì thứ tự trong một tích vô hướng (dot product) không quan trọng. Vậy $A^\top A$ đối xứng, với mọi $A$. Bài *Points as Rows* đã cho thấy vì sao.
- **Góc dưới bên phải:** cột số 1 với chính nó, $1 + 1 + 1 + 1 = 4$. Đó là số điểm.
- **Trong $A^\top b$:** cột $x$ với $b$, ${{ line.sxy_work }} = {{ line.sxy }}$, và cột số 1 với $b$, ${{ line.sy_work }} = {{ line.sy }}$.

Vậy hệ phương trình chuẩn của một đường thẳng luôn có dạng này, với $n$ điểm:

$$
\begin{bmatrix} \sum x_i^2 & \sum x_i \\[0.4em] \sum x_i & n \end{bmatrix} \begin{bmatrix} m \\[0.4em] q \end{bmatrix} = \begin{bmatrix} \sum x_i y_i \\[0.4em] \sum y_i \end{bmatrix}
$$

Bốn điểm hay bốn nghìn điểm cũng vậy. Một điểm mới thêm một hàng vào $A$ và một số hạng vào mỗi tổng, còn hệ vẫn là hai nhân hai. Đó là cách code khớp một đường thẳng với mọi điểm cạnh của một ảnh chỉ trong một lượt duyệt: nó giữ năm tổng. Bài *Lucas–Kanade Flow* dựng cùng loại ma trận này cho mỗi cửa sổ, với gradient ảnh ở hai cột.

## Ba chỗ dễ sai

- **Các cột theo thứ tự ngược lại.** Khi cột số 1 đứng đầu, các ẩn là $(q, m)$, và mọi thứ bị đảo lại: $A^\top A$ thành ${{ line.swapped | tex }}$. Đó là một hệ đúng cho $(q, m)$, nhưng không phải hệ mà trang này yêu cầu.
- **Cộng trước, nhân sau.** Phần tử góc trên bên trái là tổng các bình phương, ${{ line.sxx }}$. Nó không phải bình phương của tổng, ${{ line.sx }}^2 = {{ line.sx_squared }}$. Tương tự, $\sum x_i y_i = {{ line.sxy }}$ không phải $\sum x_i \cdot \sum y_i = {{ line.sx_sy }}$.
- **Các số 1 cũng được tính.** Phần tử góc dưới bên phải không phải $1 \cdot 1 = 1$. Một tích vô hướng có một số hạng cho mỗi hàng của $A$, nên phần tử này đếm số điểm.

## Tiếp theo

Hai phương trình và hai ẩn: hệ này có đúng một nghiệm. Giải nó, và bạn có đường thẳng.
