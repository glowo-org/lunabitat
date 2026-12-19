---
title: Pinhole Camera Projection
---
Muốn vẽ một mô hình 3D lên một bức ảnh, hay dựng lại một cảnh từ nhiều ảnh chụp, bạn phải biết mỗi điểm trong không gian rơi vào điểm ảnh (pixel) nào. Mô hình **máy ảnh lỗ kim (pinhole camera)** trả lời bằng một đường thẳng nối điểm đó với máy ảnh: đường thẳng cắt ảnh ở đâu thì đó là điểm ảnh cần tìm.

![Điểm $X$ nằm trên mặt đất, tại $(2, 4, 0)$ theo các trục của thế giới (xám; mỗi ô vuông có cạnh 1). Tính từ máy ảnh, nó ở phía trước 4, bên phải 1 và thấp hơn 0.8. Đường màu xanh lá cắt ảnh tại điểm ảnh được vẽ ở hình bên phải.](figure:point_to_pixel)

**1. Từ thế giới vào máy ảnh.** Một phép quay (rotation) $R$ và một phép tịnh tiến (translation) $t$ đổi $X$ sang **toạ độ máy ảnh (camera coordinates)**: nó nằm bên phải máy ảnh bao xa, bên dưới bao xa, và phía trước bao xa.

Các hàng của $R$ là ba hướng của máy ảnh (sang phải, xuống dưới, ra phía trước), viết theo các trục của thế giới. $t$ là gốc toạ độ thế giới trong toạ độ máy ảnh, không phải vị trí của máy ảnh. Với các số trong hình:

$$
\begin{bmatrix} X_c \\ Y_c \\ Z_c \end{bmatrix} = R X + t = \begin{bmatrix} 0.8 & 0.6 & 0 \\ 0 & 0 & -1 \\ -0.6 & 0.8 & 0 \end{bmatrix} \begin{bmatrix} 2 \\ 4 \\ 0 \end{bmatrix} + \begin{bmatrix} -3 \\ 0.8 \\ 2 \end{bmatrix} = \begin{bmatrix} 1 \\ 0.8 \\ 4 \end{bmatrix}
$$

$Z_c$ là **độ sâu (depth)**. (*The Transpose Leads Back*, một bài sau này, tìm đường ngược lại, từ máy ảnh ra thế giới.)

**2. Chia cho độ sâu.** Đặt **mặt phẳng ảnh (image plane)** phía trước máy ảnh, cách máy ảnh 1 đơn vị, rồi nhìn cảnh từ bên cạnh:

![Hai cây cọc cao bằng nhau. Cây ở xa (xanh lá) đứng tại $X$, xa gấp đôi cây ở gần (tím). Trên mặt phẳng ảnh, nó chỉ cao bằng một nửa: 0.2 so với 0.4.](figure:from_the_side)

Tam giác nhỏ tô đậm và tam giác lớn tô nhạt đồng dạng với nhau, nên $y / 1 = Y_c / Z_c$. Với $x$ cũng vậy:

$$
x = \frac{X_c}{Z_c} \qquad y = \frac{Y_c}{Z_c}
$$

**3. Từ mặt phẳng ảnh ra điểm ảnh.** $(x, y)$ được đo từ điểm nằm thẳng phía trước máy ảnh, còn điểm ảnh $(u, v)$ lại được đếm từ góc trên bên trái của ảnh. **Ma trận nội tại (intrinsic matrix)** $K$ đổi từ cách này sang cách kia:

$$
K = \begin{bmatrix} f_x & s & c_x \\ 0 & f_y & c_y \\ 0 & 0 & 1 \end{bmatrix} \qquad \begin{aligned} u &= f_x\, x + s\, y + c_x \\ v &= f_y\, y + c_y \end{aligned}
$$

- $f_x$ và $f_y$ là các **tiêu cự (focal length)**: số điểm ảnh ứng với một đơn vị của $x$ và của $y$. Khi bạn zoom vào, chúng lớn lên.
- $(c_x, c_y)$ là **điểm chính (principal point)**: điểm ảnh nằm thẳng phía trước máy ảnh.
- $s$ là **độ xiên (skew)**: nó đẩy mỗi hàng sang ngang $s\,y$ điểm ảnh. Ở máy ảnh thật, nó gần như bằng 0.

![Cùng một ngôi nhà, nhìn qua $K$ của ví dụ bên dưới (nét đứt) và qua $K$ đã đổi một thành phần (xanh lá). Các chấm tròn là điểm chính.](figure:numbers_of_k)

**Gộp thành một công thức.** Nhân với $K$ trước, để phép chia đến cuối:

$$
\begin{bmatrix} u' \\ v' \\ w' \end{bmatrix} = K (R X + t) \qquad (u, v) = \left(\frac{u'}{w'}, \frac{v'}{w'}\right)
$$

Hàng cuối của $K$ là $(0, 0, 1)$, nên $w' = Z_c$: số thứ ba giữ độ sâu cho đến lúc bạn chia cho nó. $(u', v', w')$ là **toạ độ thuần nhất (homogeneous coordinates)** của điểm ảnh. Với $K$ của ví dụ, $X$ cho $(300, 240, 4)$, tức là điểm ảnh $(75, 60)$.

## Nhiệm vụ

```python
def solve(points: np.ndarray, K: np.ndarray, R: np.ndarray, t: np.ndarray) -> np.ndarray
```

- `points` có kích thước `(N, 3)`, $1 \le N \le 1\,000\,000$; `K` và `R` có kích thước `(3, 3)` (`R` là một phép quay), `t` có kích thước `(3,)`.
- Mọi điểm đều nằm phía trước máy ảnh ($w' > 0$).
- Trả về một mảng `(N, 2)` chứa toạ độ điểm ảnh $(u, v)$, không làm tròn.

## Ví dụ

```python
K = np.array([[100, 0, 50], [0, 100, 40], [0, 0, 1]], float)
solve(np.array([[0, 0, 5], [1, 2, 10]], float), K, np.eye(3), np.zeros(3))
# [[50, 40], [60, 60]]
```

Ở đây $R$ và $t$ không làm thay đổi gì. Điểm thứ hai có $x = 0.1$ và $y = 0.2$, nên $u = 100 \cdot 0.1 + 50 = 60$ và $v = 100 \cdot 0.2 + 40 = 60$. Điểm thứ nhất nằm thẳng phía trước máy ảnh, nên nó rơi đúng vào điểm chính.

## Ghi chú

Vì `points` lưu mỗi điểm trên một hàng, $R X$ cho tất cả các điểm cùng lúc là `points @ R.T`. Với $K$ cũng theo quy tắc đó. Cẩn thận: `points @ R` vẫn chạy, nhưng nó quay theo chiều ngược lại, và ví dụ ở trên không làm lộ ra lỗi này, vì $R$ của nó là ma trận đơn vị. Hãy thử code của bạn với các số ở bước 1. *Points as Rows* giải thích ma trận chuyển vị (transpose).
