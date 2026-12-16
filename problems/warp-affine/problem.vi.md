Xoay, co giãn, trượt hay dịch chuyển một ảnh: mỗi phép như vậy là một ma trận 2×3 $M$, áp vào vị trí của từng điểm ảnh (pixel). Tăng cường dữ liệu (data augmentation) cho tập huấn luyện, căn hai bức ảnh cho khớp nhau, hay nắn thẳng một trang giấy scan đều làm đúng việc này.

![Chữ F bên trái đi qua $M$ và hiện ra ở bên phải: bị trượt, bị xoay và bị dời đi. Một bước sang phải trong ảnh vào (xanh dương) trở thành $a_1$, một bước xuống dưới (cam) trở thành $a_2$, còn pixel $(0, 0)$ rơi vào $t$ (tím).](figure:roles_of_m)

**Toạ độ.** Một vị trí trong ảnh là $(x, y)$: $x$ là cột, đếm sang phải, còn $y$ là hàng, đếm xuống dưới. Tâm các pixel nằm ở các số nguyên, nên `image[y, x]` là giá trị tại điểm $(x, y)$.

**Ma trận.** Viết $M = [\,A \mid t\,]$: $A$ là khối 2×2 bên trái, còn $t$ là cột cuối. $M$ đưa một điểm $(x, y)$ của ảnh vào (input) tới điểm $(x', y')$ của ảnh ra (output):

$$
\begin{bmatrix} x' \\ y' \end{bmatrix} = M \begin{bmatrix} x \\ y \\ 1 \end{bmatrix} = A \begin{bmatrix} x \\ y \end{bmatrix} + t
$$

Khối $A$ xoay, co giãn và làm trượt (shear) lưới pixel. Cột đầu $a_1$ của nó là chỗ mà một bước sang phải đi tới, còn cột thứ hai $a_2$ là chỗ mà một bước xuống dưới đi tới. Cột $t$ dịch mọi thứ đi: điểm $(0, 0)$ rơi vào $t$. Nếu phần này còn mới với bạn, *Where the Basis Lands* và *Rotation, Scale, Shear, Mirror* trình bày nó từng bước một.

Ảnh ra có cùng kích thước với ảnh vào, `(H, W)`.

**Kéo về, đừng đẩy đi.** Ý tưởng đầu tiên là lấy từng pixel của ảnh vào, đưa nó qua $M$, rồi ghi giá trị của nó vào chỗ nó rơi xuống. Cách này để lại lỗ hổng. Khi ảnh to ra hoặc bị xoay, các điểm rơi nằm lọt giữa các pixel của ảnh ra, và có những pixel ra không nhận được gì.

Vậy hãy đi theo chiều ngược lại. Với mỗi pixel ra $(x', y')$, hãy hỏi nó đến từ đâu: **điểm nguồn** (source) $(x, y)$ của nó, tìm bằng ánh xạ ngược $M^{-1}$. Mỗi pixel ra có đúng một điểm nguồn, nên không pixel nào bị bỏ trống. Đó là **ánh xạ ngược** (inverse mapping), và các thư viện xử lý ảnh đều warp theo cách này.

![Bên trái, chiều thuận: các chấm xanh dương là tâm pixel của ảnh vào được đẩy qua $M$, mỗi chấm tô pixel ra mà nó rơi vào (xanh nhạt); các pixel ra màu đỏ không nhận được giá trị nào. Bên phải, chiều ngược: mỗi pixel ra của ảnh đã warp, khi kéo về qua $M^{-1}$, cho một điểm xanh lá trong ảnh vào.](figure:forward_and_inverse)

**Đọc giá trị giữa các pixel.** Điểm nguồn hiếm khi trùng tâm một pixel. Nó nằm giữa bốn pixel của ảnh vào, và bạn trộn giá trị của chúng bằng **nội suy song tuyến tính** (bilinear interpolation), như trong *Bilinear Resize*. Gọi $I$ là ảnh vào, $I[y, x]$ = `image[y, x]`, và

$$
x_0 = \lfloor x \rfloor, \qquad x_1 = \min(x_0 + 1,\ W - 1), \qquad f_x = x - x_0
$$

với $y$ cũng vậy, thay $W$ bằng $H$. Giá trị ra là

$$
(1 - f_y)(1 - f_x)\, I[y_0, x_0] + (1 - f_y)\, f_x\, I[y_0, x_1] + f_y (1 - f_x)\, I[y_1, x_0] + f_y f_x\, I[y_1, x_1]
$$

Mỗi trọng số là một diện tích. Điểm nguồn cắt ô vuông giữa bốn pixel thành bốn hình chữ nhật, và mỗi pixel nhận diện tích của hình chữ nhật nằm đối diện với nó. Nhờ vậy pixel gần hơn nhận phần lớn hơn, và bốn phần cộng lại bằng 1. Chẳng hạn, với $f_x = 0.25$ và $f_y = 0$, giá trị là $0.75\, I[y_0, x_0] + 0.25\, I[y_0, x_1]$.

![Điểm nguồn $(x, y)$ (xanh lá) và bốn pixel quanh nó. Trọng số của mỗi pixel là hình chữ nhật cùng màu với nó, nằm ở phía bên kia điểm nguồn.](figure:bilinear_weights)

**Ra ngoài ảnh vào.** Nếu $x < 0$, $x > W - 1$, $y < 0$ hoặc $y > H - 1$, pixel ra bằng 0. Để ý rằng giới hạn là *tâm* của các pixel ngoài cùng, chứ không phải mép ngoài của chúng: một điểm nguồn nằm ở nửa ngoài của một pixel ở rìa đã là ở ngoài. Một điểm nguồn nằm đúng trên cột cuối, $x = W - 1$, thì ở trong. Khi đó $x_1 = \min(W, W - 1) = x_0$ và $f_x = 0$, nên chỉ cột đó được tính. Hàng cuối cũng vậy.

![Một ảnh vào 4×3. Các điểm nguồn nằm trong hình chữ nhật nét đứt đi qua tâm các pixel ngoài cùng (xanh lá) nhận được giá trị; các điểm đỏ cho 0, kể cả hai điểm vẫn còn nằm trên một pixel.](figure:inside_or_not)

## Nhiệm vụ

```python
def solve(image: np.ndarray, M: np.ndarray) -> np.ndarray
```

- `image` có kích thước `(H, W)`, giá trị trong $[0, 1]$, $1 \le H, W \le 1024$; `M` có kích thước `(2, 3)` và khả nghịch.
- Trả về ảnh đã warp, kích thước `(H, W)`.

## Ví dụ

```python
image = np.arange(9, dtype=float).reshape(3, 3)
M = np.array([[1, 0, 1], [0, 1, 0]], float)     # shift right by one pixel
solve(image, M)
# [[0, 0, 1],
#  [0, 3, 4],
#  [0, 6, 7]]
```

Ở đây $A$ là ma trận đơn vị và $t = (1, 0)$, tức là dịch sang phải một pixel. Pixel ra ở $x' = 0$ đến từ $x = -1$, nằm ngoài ảnh vào, nên cột đầu tiên bằng 0. (Ví dụ dùng các giá trị từ 0 đến 8 cho dễ đọc; giá trị nào cũng được.)

## Ghi chú

Để có $M^{-1}$, thêm hàng $[0, 0, 1]$ vào dưới $M$ cho thành ma trận 3×3, rồi nghịch đảo nó; hai hàng đầu của kết quả là ánh xạ ngược. *Undoing a Warp* làm việc này bằng tay. Hãy tính điểm nguồn của mọi pixel ra cùng một lúc: `np.meshgrid` cho mọi $x'$ và mọi $y'$ dưới dạng hai mảng.

OpenCV cũng làm y như vậy: `cv2.warpAffine` nhận $M$ theo chiều thuận và tự nghịch đảo nó, trừ khi bạn truyền cờ `WARP_INVERSE_MAP` để báo rằng bạn đã đưa sẵn $M^{-1}$.
