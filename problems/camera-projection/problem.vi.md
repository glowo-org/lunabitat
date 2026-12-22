Mọi phương pháp thị giác 3D đều bắt đầu từ **mô hình máy ảnh lỗ kim (pinhole)**: đường thẳng nối một điểm $X$ trong thế giới với máy ảnh cắt ảnh ở điểm ảnh nào thì $X$ hiện ra ở điểm ảnh đó.

![Hai ngôi nhà to bằng nhau, nhưng ngôi nhà có độ sâu gấp đôi hiện ra trên ảnh chỉ to bằng một nửa.](figure:through_the_image)

Phép quay $R$ và phép tịnh tiến $t$ đưa $X$ [vào hệ toạ độ của máy ảnh](concept:rigid-transform) ($x$ sang phải, $y$ xuống dưới, $z$ ra phía trước), rồi **ma trận nội tham số (intrinsic matrix)** $K$ chiếu nó thành một điểm ảnh, viết bằng [toạ độ thuần nhất (homogeneous coordinates)](concept:homogeneous-coordinates):

$$
[u', v', w']^\top = K (R X + t) \qquad (u, v) = \left(\frac{u'}{w'}, \frac{v'}{w'}\right)
$$

$K = \begin{bmatrix} f_x & s & c_x \\ 0 & f_y & c_y \\ 0 & 0 & 1 \end{bmatrix}$ chứa các tiêu cự (focal length) $f_x, f_y$, độ xiên (skew) $s$ (thường bằng 0) và điểm chính (principal point) $(c_x, c_y)$.

Hàng cuối làm cho $w'$ bằng **độ sâu (depth)** $z$ của điểm, và phép chia cho độ sâu làm vật ở xa nhỏ đi. Tiêu cự phóng to hay thu nhỏ hình, còn điểm chính dời hình đi.

## Nhiệm vụ

```python
def solve(points: np.ndarray, K: np.ndarray, R: np.ndarray, t: np.ndarray) -> np.ndarray
```

- `points` có kích thước `(N, 3)`, $1 \le N \le 1\,000\,000$; `K`, `R` có kích thước `(3, 3)` (`R` là một phép quay), `t` có kích thước `(3,)`.
- Mọi điểm đều nằm phía trước máy ảnh ($w' > 0$).
- Trả về một mảng `(N, 2)` gồm các toạ độ điểm ảnh $(u, v)$.

## Ví dụ

```python
K = np.array([[100, 0, 50], [0, 100, 40], [0, 0, 1]], float)
solve(np.array([[0, 0, 5], [1, 2, 10]], float), K, np.eye(3), np.zeros(3))
# [[50, 40], [60, 60]]
```

## Ghi chú

Vì `points` lưu mỗi điểm thành một hàng, $R X$ cho mọi điểm cùng một lúc là `points @ R.T`.
