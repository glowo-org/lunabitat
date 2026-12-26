Mô hình lỗ kim (pinhole) trong *Pinhole Camera Projection* giữ cho đường thẳng vẫn thẳng. Ống kính (lens) thật thì không: ống kính góc rộng làm ảnh phình ra như cái thùng (barrel), ống kính tiêu cự dài làm ảnh thắt vào như cái gối cắm kim (pincushion). Việc hiệu chuẩn máy ảnh (calibration) đo độ méo (distortion) đó bằng năm con số, và mọi phương pháp hình học ở các bước sau (homography, triangulation, tư thế máy ảnh) đều cần ảnh đã được khử méo trước.

Nhưng mô hình dùng năm con số ấy chỉ tính được chiều xuôi: từ nơi một điểm đáng lẽ phải nằm ra nơi ống kính đặt nó. Trong bài này, bạn đi theo chiều ngược lại. Không có công thức nào cho chiều này, nên bạn phải tiến dần từng bước tới đáp án.

**Mô hình Brown–Conrady**, đúng như OpenCV định nghĩa, nhận điểm ảnh lý tưởng $(u, v)$, nơi một máy ảnh lỗ kim hoàn hảo sẽ thấy điểm đó, và cho ra điểm ảnh bị méo $(u_d, v_d)$, nơi ống kính thật sự đặt nó.

![Ống kính trong Ví dụ bẻ cong lưới đường thẳng màu xám thành lưới màu xanh dương. Bạn nhận $(98, 104)$ và phải tìm ra $(110, 120)$.](figure:grid)

Mô hình tính trên [toạ độ chuẩn hoá (normalised coordinates)](concept:camera-intrinsics), nên điểm ảnh phải đi qua $K$ cả ở đầu vào lẫn đầu ra:

$$
x = \frac{u - c_x}{f_x} \qquad y = \frac{v - c_y}{f_y}
$$

$$
r^2 = x^2 + y^2
$$

$$
\mathrm{radial} = 1 + k_1 r^2 + k_2 r^4 + k_3 r^6
$$

$$
x_d = x \cdot \mathrm{radial} + 2 p_1 x y + p_2 (r^2 + 2 x^2)
$$

$$
y_d = y \cdot \mathrm{radial} + p_1 (r^2 + 2 y^2) + 2 p_2 x y
$$

$$
u_d = f_x \cdot x_d + c_x \qquad v_d = f_y \cdot y_d + c_y
$$

$K = \begin{bmatrix} f_x & 0 & c_x \\ 0 & f_y & c_y \\ 0 & 0 & 1 \end{bmatrix}$, không có độ xiên (skew). $k_1, k_2, k_3$ là các hệ số xuyên tâm (radial) ($k_1$ âm thì ảnh phình như cái thùng), còn $p_1, p_2$ là các hệ số tiếp tuyến (tangential) (ống kính không hoàn toàn song song với cảm biến). Chúng được xếp theo thứ tự của OpenCV, với $k_3$ ở cuối: `dist = [k1, k2, p1, p2, k3]`.

Bạn nhận các điểm ảnh bị méo, tức là các điểm đo được trong ảnh chụp, và phải trả về các điểm ảnh lý tưởng. Mô hình là một đa thức bậc 7 theo $x$ và $y$, vì thế hàm ngược của nó không có công thức.

## Nhiệm vụ

```python
def solve(points: np.ndarray, K: np.ndarray, dist: np.ndarray) -> np.ndarray
```

- `points` có kích thước `(N, 2)`, $1 \le N \le 1\,000\,000$: các điểm ảnh bị méo $(u_d, v_d)$, float64.
- `K` có kích thước `(3, 3)` như ở trên, dùng cho ảnh rộng tối đa 4000 điểm ảnh; `dist` có kích thước `(5,)` và có thể toàn số 0.
- Trả về một mảng `(N, 2)`: điểm ảnh lý tưởng $(u, v)$ của mỗi điểm.
- Đáp án là duy nhất. Trong mỗi test, mọi điểm đúng đều nằm trong một bán kính chuẩn hoá $r \le R$ ($R$ không được cho, và lớn nhất là 1.5). Trên cả hình tròn đó, ống kính không bao giờ gấp ảnh chồng lên chính nó: mô hình xuôi là một-một (one-to-one), nên mỗi điểm ảnh đã cho ứng với đúng một điểm của hình tròn. Nếu bắt đầu từ chính điểm bị méo, các phép lặp trong phần Ghi chú hội tụ về điểm đúng.
- Phải xử lý cả triệu điểm cùng lúc: một vòng lặp Python qua từng điểm là quá chậm.

## Cách chấm

Mỗi điểm trả về phải cách điểm lý tưởng đúng không quá $10^{-6}$ điểm ảnh.

## Ví dụ

```python
K = np.array([[100, 0, 50], [0, 100, 40], [0, 0, 1]], float)
dist = np.array([-0.2, 0, 0, 0, 0])          # k1 only: a barrel
points = np.array([[50, 40], [130, 40], [50, 87.5], [98, 104]], float)
solve(points, K, dist)
# [[ 50,  40],
#  [150,  40],
#  [ 50,  90],
#  [110, 120]]
```

Hãy thử lại điểm cuối theo chiều xuôi: $(110, 120)$ có toạ độ chuẩn hoá $(0.6, 0.8)$, nên $r^2 = 1$ và $\mathrm{radial} = 1 - 0.2 = 0.8$; ống kính kéo nó vào $(0.48, 0.64)$, tức là điểm ảnh $(98, 104)$. Bạn có thể thử lại mọi đáp án của mình theo cách này mà không cần lời giải mẫu.

## Ghi chú

- [Phép lặp điểm bất động (fixed-point iteration)](concept:fixed-point-iteration), cách mà `undistortPoints` của OpenCV dùng, và [phương pháp Newton (Newton's method)](concept:newtons-method) đều giải được bài này. Phương pháp Newton cần ít vòng hơn hẳn, nhưng mỗi vòng tốn hơn.
- Hãy dừng khi trong một vòng không còn điểm nào di chuyển quá $10^{-9}$ điểm ảnh, chứ đừng dừng sau một số vòng cố định: ống kính méo nhẹ chỉ cần vài vòng, ống kính méo mạnh cần nhiều vòng. Độ dài của bước cuối không phải là sai số còn lại: nếu mỗi vòng chỉ giảm sai số còn một nửa, sai số còn lại lớn bằng bước cuối; nếu sai số giảm chậm hơn thế, nó còn lớn hơn bước cuối.
- Làm méo thêm một lần với `-dist` là một cách làm tắt phổ biến, nhưng chỉ là xấp xỉ bậc nhất của hàm ngược.
