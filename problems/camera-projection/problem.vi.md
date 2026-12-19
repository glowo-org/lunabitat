Máy ảnh biến một vị trí trong thế giới thành một điểm ảnh (pixel). Dựng lại cảnh 3D từ nhiều ảnh (structure from motion), ước lượng tư thế (pose estimation) và thực tế tăng cường (augmented reality) đều bắt đầu từ bước này, và mô hình chúng dùng là **máy ảnh lỗ kim** (pinhole camera): ánh sáng đi theo đường thẳng, và mọi đường thẳng đó đều đi qua một điểm, chính là máy ảnh.

![Hãy đi theo đường nét đứt từ điểm $X$, đỉnh mái phía trước, tới máy ảnh. Nó cắt mặt phẳng ảnh tại pixel $(u, v)$. Làm như vậy với mọi điểm của ngôi nhà, bạn có ảnh của nó (xanh lá). Các mũi tên xám $x_w$, $y_w$, $z_w$ là các trục của thế giới; $x$, $y$ và $z$ là các trục của máy ảnh. Tam giác nhỏ đánh dấu cạnh trên của ảnh.](figure:through_the_image)

Bạn đi từ $X$ tới $(u, v)$ qua ba bước.

**1. Vào toạ độ máy ảnh.** Điểm $X$ được cho trong toạ độ thế giới. Nhưng với bức ảnh, điều quan trọng là điểm đó nằm ở đâu *khi nhìn từ máy ảnh*. Một phép quay (rotation) $R$ và một phép tịnh tiến (translation) $t$ cho bạn điều đó:

$$
\begin{bmatrix} x \\ y \\ z \end{bmatrix} = R X + t
$$

Giờ $x$ cho biết điểm nằm bên phải máy ảnh bao xa, $y$ cho biết nó nằm bên dưới bao xa, và $z$ cho biết nó nằm phía trước bao xa. Số $z$ này là **độ sâu** (depth). (*The Transpose Leads Back* xem xét kỹ $R$ và $t$.)

**2. Chia cho độ sâu.** Vật ở xa trông nhỏ. Để thấy vì sao, hãy nhìn máy ảnh từ bên cạnh:

![Hai điểm có cùng $y$, một điểm sâu gấp đôi điểm kia. Đường đen đậm là ảnh, cách máy ảnh một khoảng $f$. Điểm ở xa rơi vào chỗ cách trục $z$ chỉ bằng một nửa: 0.5 thay vì 1.](figure:near_and_far)

Gọi $h$ là khoảng cách từ trục $z$ tới chỗ một điểm rơi vào trên ảnh. Hãy lấy một điểm. Tam giác nhỏ từ máy ảnh tới ảnh và tam giác lớn từ máy ảnh tới điểm đó có cùng hình dạng (đồng dạng), nên các cạnh của chúng có cùng tỉ lệ:

$$
\frac{h}{f} = \frac{y}{z} \qquad \text{nên} \qquad h = f\,\frac{y}{z}
$$

Trong hình, $h = 2 \cdot \frac{2}{4} = 1$ với điểm ở gần và $h = 2 \cdot \frac{2}{8} = 0.5$ với điểm ở xa. Với $x$ cũng vậy, khi nhìn từ trên xuống. Khoảng cách $f$ là **tiêu cự** (focal length). Đo nó bằng pixel thì $h$ cũng ra pixel.

**3. Đếm từ góc ảnh.** Đến đây bạn vẫn đo từ trục $z$, nhưng một pixel $(u, v)$ được đếm từ góc trên bên trái của ảnh: $u$ sang phải, $v$ xuống dưới. Trục $z$ cắt ảnh tại **điểm chính** (principal point) $(c_x, c_y)$, nên bạn cộng $c_x$ để có $u$ và cộng $c_y$ để có $v$. Tất cả các số này nằm trong một ma trận, **ma trận nội tham số** (intrinsic matrix):

$$
K = \begin{bmatrix} f_x & s & c_x \\ 0 & f_y & c_y \\ 0 & 0 & 1 \end{bmatrix}
$$

- $f_x$ và $f_y$ là tiêu cự, đếm bằng chiều rộng pixel và bằng chiều cao pixel. Chúng bằng nhau khi pixel là hình vuông.
- $c_x$ và $c_y$ là điểm chính.
- $s$ là **độ xiên** (skew): nó làm ảnh nghiêng sang một bên. Ở hầu hết máy ảnh nó gần bằng 0, nhưng đừng bỏ qua nó trong bài này.

![Một ngôi nhà, nhìn từ cùng một chỗ, với ba ma trận $K$. Chấm tím là điểm chính. Giữa: tiêu cự dài gấp đôi làm mọi thứ cách chấm tím xa gấp đôi. Phải: một điểm chính khác làm cả bức ảnh dời đi.](figure:what_k_does)

**Gộp lại.** Nhân với $K$ trước, rồi chia ở bước cuối:

$$
\begin{bmatrix} u' \\ v' \\ w' \end{bmatrix} = K (R X + t) \qquad (u, v) = \left(\frac{u'}{w'},\ \frac{v'}{w'}\right)
$$

Viết ra từng hàng, với $(x, y, z)$ của bước 1:

$$
u' = f_x\,x + s\,y + c_x\,z \qquad v' = f_y\,y + c_y\,z \qquad w' = z
$$

Chia cho $z$, bạn được $u = f_x \frac{x}{z} + s\,\frac{y}{z} + c_x$ và $v = f_y \frac{y}{z} + c_y$: bước 2 và bước 3 cùng một lúc. Ba số $(u', v', w')$ là **toạ độ thuần nhất** (homogeneous coordinates) của pixel: nhân cả ba với cùng một số (khác 0), pixel vẫn như cũ.

## Nhiệm vụ

```python
def solve(points: np.ndarray, K: np.ndarray, R: np.ndarray, t: np.ndarray) -> np.ndarray
```

- `points` có kích thước `(N, 3)`, mỗi hàng là một điểm $X$ của thế giới, $1 \le N \le 1\,000\,000$; `K`, `R` có kích thước `(3, 3)` (`R` là một phép quay), `t` có kích thước `(3,)`.
- Mọi điểm đều nằm phía trước máy ảnh ($w' > 0$).
- Trả về một mảng `(N, 2)` gồm các toạ độ pixel $(u, v)$, mỗi điểm một hàng, theo đúng thứ tự ban đầu. Đừng làm tròn chúng.

## Ví dụ

```python
K = np.array([[100, 0, 50], [0, 100, 40], [0, 0, 1]], float)
solve(np.array([[0, 0, 5], [1, 2, 10]], float), K, np.eye(3), np.zeros(3))
# [[50, 40], [60, 60]]
```

Ở đây $R$ là ma trận đơn vị và $t$ bằng không, nên các trục của thế giới cũng là các trục của máy ảnh. Điểm thứ nhất nằm thẳng phía trước, nên nó rơi đúng vào điểm chính. Điểm thứ hai cho $(u', v', w') = (600, 600, 10)$, và chia cho 10 thì được pixel $(60, 60)$.

## Ghi chú

Một vòng lặp Python qua một triệu điểm thì quá chậm, nên hãy di chuyển mọi điểm bằng một phép nhân ma trận. Cẩn thận: trong công thức, $X$ là một cột, nhưng `points` lưu mỗi $X$ thành một hàng. $R X$ cho mọi điểm cùng một lúc là `points @ R.T`. Với `points @ R`, bạn không nhận được lỗi nào, chỉ có các pixel sai. *Points as Rows* giải thích phép chuyển vị (transpose) đó từ đâu ra.
