Từ khung hình (frame) này sang khung hình kế tiếp của một video, mỗi điểm đã đi đâu? Độ dịch chuyển đó gọi là **luồng quang học (optical flow)**. Bám theo vật thể (tracking), chống rung video và ước lượng chuyển động của máy ảnh (visual odometry) đều dựa trên nó. Phương pháp **Lucas–Kanade** tìm một chuyển động nhỏ chỉ từ gradient, không cần dò tìm. Một điểm ảnh cho một phương trình với hai ẩn. Cả một cửa sổ (window) thì cho nhiều phương trình, và ma trận của hệ đó cho biết kết quả có đáng tin hay không.

Giả sử vùng ảnh quanh một điểm giữ nguyên độ sáng khi dịch đi một đoạn nhỏ $(u, v)$: $\texttt{frame2}[y + v, x + u] \approx \texttt{frame1}[y, x]$. [Xấp xỉ bậc nhất](concept:taylor-approximation) cho mỗi điểm ảnh một phương trình, gọi là phương trình **độ sáng không đổi (brightness constancy)**

$$
I_x \cdot u + I_y \cdot v + I_t = 0
$$

trong đó các đạo hàm được tính đúng như sau:

$$
I_x[y, x] = \frac{\texttt{frame1}[y, x+1] - \texttt{frame1}[y, x-1]}{2}
$$

$$
I_y[y, x] = \frac{\texttt{frame1}[y+1, x] - \texttt{frame1}[y-1, x]}{2}
$$

$$
I_t[y, x] = \texttt{frame2}[y, x] - \texttt{frame1}[y, x]
$$

Một phương trình là chưa đủ. Vì vậy hãy lấy mọi điểm ảnh của cửa sổ $(2r+1) \times (2r+1)$ có tâm tại điểm đang xét, giả định chúng có chung một $(u, v)$, rồi giải các phương trình của chúng bằng [bình phương tối thiểu (least squares)](concept:least-squares). Gọi $S_{ab}$ là tổng của $I_a \cdot I_b$ trên cửa sổ (mọi điểm ảnh đều có trọng số 1), hệ phương trình chuẩn (normal equations) là

$$
\begin{bmatrix} S_{xx} & S_{xy} \\ S_{xy} & S_{yy} \end{bmatrix} \begin{bmatrix} u \\ v \end{bmatrix} = -\begin{bmatrix} S_{xt} \\ S_{yt} \end{bmatrix}
$$

Thêm phương trình chỉ có ích khi chúng khác nhau. Trên một cạnh (edge) thẳng, mọi gradient đều cùng hướng, vuông góc với cạnh, nên điểm ảnh nào cũng cho biết cùng một điều về $(u, v)$, còn chuyển động dọc theo cạnh thì vẫn không biết được. Đây là **bài toán khẩu độ (aperture problem)**. Chỉ khi có gradient theo hai hướng, ở một góc (corner) hay một vùng có vân, thì cả $u$ và $v$ mới được xác định.

![Những gì thấy được qua một cửa sổ nhỏ: một hình trước khi dịch chuyển (nét đứt) và sau khi dịch chuyển (màu xám). Ở cạnh, hai chuyển động khác nhau cho cùng một hình ảnh; ở góc thì không.](figure:aperture)

Ma trận ở trên, tức [tensor cấu trúc (structure tensor)](concept:structure-tensor) của cửa sổ, phân biệt được các trường hợp này. Trị riêng (eigenvalue) nhỏ nhất của nó là

$$
\lambda_\text{min} = \frac{S_{xx} + S_{yy}}{2} - \sqrt{\left(\frac{S_{xx} - S_{yy}}{2}\right)^2 + S_{xy}^2}
$$

Nó đo mức biến thiên của độ sáng trong cửa sổ, dọc theo hướng có ít biến thiên nhất: với một cạnh thẳng hoàn hảo, nó bằng 0.

- Nếu $\lambda_\text{min} < \texttt{min\_eig}$, cửa sổ không đủ để xác định chuyển động: luồng của điểm đó là $(0, 0)$.
- Ngược lại, luồng là nghiệm $(u, v)$ của hệ: chỉ một bước, không lặp, không dùng kim tự tháp ảnh (pyramid).

## Nhiệm vụ

```python
def solve(frame1: np.ndarray, frame2: np.ndarray, points: np.ndarray, r: int, min_eig: float) -> np.ndarray
```

- `frame1`, `frame2` có cùng kích thước `(H, W)`, giá trị thực hữu hạn, $2r + 3 \le H, W \le 1024$.
- $1 \le r \le 10$, $\texttt{min\_eig} > 0$.
- `points` có kích thước `(N, 2)`, $1 \le N \le 400\,000$. Mỗi hàng là một điểm ảnh có toạ độ nguyên $(x, y)$, $x$ là cột, với $r + 1 \le x \le W - r - 2$ và $r + 1 \le y \le H - r - 2$: mọi điểm ảnh của cửa sổ đều có đủ bốn điểm ảnh kề nằm trong ảnh. Các điểm có thể trùng nhau.
- Trả về một mảng `(N, 2)`: hàng $i$ là luồng $(u, v)$ của `points[i]`, $u$ dọc theo $x$ (cột) và $v$ dọc theo $y$ (hàng).

## Cách chấm

Mỗi giá trị được lệch không quá $10^{-6}$ so với đáp án (sai số tương đối nếu đáp án lớn hơn 1). Trong mọi test, $\lambda_\text{min}$ của mỗi điểm khác `min_eig` hơn 2%, nên sai số làm tròn không bao giờ quyết định một điểm rơi vào trường hợp nào.

## Ví dụ

```python
x, y = np.meshgrid(np.arange(7.0), np.arange(7.0))

frame1 = x * y                # brightness changes along x and along y
frame2 = (x - 0.5) * y        # the same pattern, 0.5 pixel to the right
solve(frame1, frame2, np.array([[3, 3], [2, 4]]), 1, 1.0)   # [[0.5, 0], [0.5, 0]]

frame1 = 2 * x                # a ramp: brightness changes along x only
frame2 = 2 * (x - 0.5)        # 0.5 pixel to the right... or that and any amount up or down
solve(frame1, frame2, np.array([[3, 3]]), 1, 1.0)           # [[0, 0]]
```

Ở lần gọi thứ nhất, $I_x = y$, $I_y = x$ và $I_t = -0.5 \cdot y$: $(0.5, 0)$ thoả mãn phương trình $y \cdot u + x \cdot v = 0.5 \cdot y$ của mọi điểm ảnh, và quanh `(3, 3)`, ma trận `[[87, 81], [81, 87]]` có $\lambda_\text{min} = 6 \ge 1$. Ở lần gọi thứ hai, $I_x = 2$, $I_y = 0$: ma trận là `[[36, 0], [0, 0]]`, $\lambda_\text{min} = 0$, và không giá trị $v$ nào tốt hơn giá trị nào: đó chính là bài toán khẩu độ.

## Ghi chú

Các bộ bám điểm (tracker) cũng dùng chính trị riêng này để chọn những điểm nên bám theo ("good features to track").

Dùng vòng lặp Python để tính tổng trên cửa sổ của từng điểm thì quá chậm với 400 000 điểm; gom mọi cửa sổ lại cùng một lúc cũng vậy (với $r = 10$, mỗi điểm có 441 giá trị). Mỗi tổng trong năm tổng là một bộ lọc hộp (box filter) áp lên cả một ảnh, tính bằng [tổng tích luỹ (running sum)](concept:integral-images) để chi phí không tăng theo $r$; sau đó mỗi điểm chỉ cần lấy giá trị của mình từ kết quả.
