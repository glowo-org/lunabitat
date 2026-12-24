## Mỗi ẩn một phương trình

Hệ phương trình chuẩn (normal equations) của bạn là

$$
{{ line.N | tex }} \begin{bmatrix} m \\ q \end{bmatrix} = {{ line.r | tex }}
$$

![Ma trận $A$ và $A^\top A$ của bạn. Mỗi ô của $A^\top A$ là tích vô hướng của hai cột của $A$: cột $x$ với chính nó (xanh dương), cột số 1 với chính nó (cam), và cột này với cột kia (tím).](figure:normal_cells)

Nhân vô hướng với cột số 1 chỉ là cộng lại, còn cột số 1 nhân với chính nó thì đếm số điểm. Vì vậy, khi khớp một đường thẳng với $n$ điểm, các ô luôn là những tổng này:

$$
\begin{bmatrix} \sum x_i^2 & \sum x_i \\[0.4em] \sum x_i & n \end{bmatrix} \begin{bmatrix} m \\[0.4em] q \end{bmatrix} = \begin{bmatrix} \sum x_i y_i \\[0.4em] \sum y_i \end{bmatrix}
$$

Dù là bốn điểm hay bốn nghìn điểm, hệ vẫn chỉ có hai phương trình và hai ẩn: thêm một điểm chỉ là thêm một số hạng vào mỗi tổng. Nhờ vậy *Lucas–Kanade Flow* mới đủ sức giải một hệ như thế cho từng cửa sổ của ảnh.

## Vì sao phải là mọi cột

Giả sử phần dư (leftover) vẫn còn một phần dọc theo một cột nào đó. Khi ấy bạn có thể thay đổi ẩn của cột đó một chút, như đã thay đổi độ lợi (gain) ở checkpoint 1, để bỏ phần ấy đi. Phần dư sẽ ngắn hơn. Vì vậy phần dư ngắn nhất không có phần nào dọc theo bất kỳ cột nào.

## Bình phương trước, cộng sau

Ô trên cùng bên trái là tổng các bình phương, ${{ line.sxx_work }} = {{ line.sxx }}$. Chỗ dễ sai là cộng trước: bình phương của tổng là ${{ line.sx }}^2 = {{ line.sx_squared }}$.

## Tiếp theo

Hai phương trình, hai ẩn: giải hệ này là bạn có đường thẳng.
