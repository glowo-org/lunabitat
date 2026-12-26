**Momen của hình (image moments)** tóm tắt một hình bằng vài con số: diện tích, trọng tâm (centroid), và hướng của hình. Đây là loại số đo hình dạng (shape descriptor) ít tốn công tính nhất, và là nền tảng của nhiều phương pháp nhận dạng cổ điển.

![Đốm (blob) này có diện tích 23 điểm ảnh và trọng tâm tại $(5, 3)$. Góc $\theta$ của nó khoảng 30°: dương, vì đốm đi xuống về bên phải.](figure:blob)

Với một mặt nạ nhị phân (binary mask), gọi $x$ là chỉ số cột và $y$ là chỉ số hàng của mỗi điểm ảnh tiền cảnh (foreground). Gọi $N$ là số điểm ảnh tiền cảnh (chính là diện tích). Các tổng dưới đây đều lấy trên những điểm ảnh đó:

$$
c_x = \frac{1}{N}\sum x \qquad c_y = \frac{1}{N}\sum y
$$

$$
\mu_{20} = \sum (x - c_x)^2 \qquad \mu_{02} = \sum (y - c_y)^2 \qquad \mu_{11} = \sum (x - c_x)(y - c_y)
$$

$$
\theta = \tfrac{1}{2}\operatorname{atan2}\!\left(2\mu_{11},\ \mu_{20} - \mu_{02}\right)
$$

$\theta$ là góc (tính bằng radian, trong $(-\pi/2, \pi/2]$) của **trục dài (major axis)**, tức [hướng mà hình trải rộng nhất](concept:principal-direction). Góc này đo từ trục $x$, dương khi quay về phía $y$ tăng (xuống dưới trong ảnh).

## Nhiệm vụ

```python
def solve(mask: np.ndarray) -> np.ndarray
```

- `mask` có kích thước `(H, W)`, dtype `bool`, có ít nhất 2 điểm ảnh tiền cảnh và luôn xác định được trục dài, $1 \le H, W \le 2048$.
- Trả về $[c_x, c_y, \theta]$ dưới dạng một mảng kích thước `(3,)`.

## Ví dụ

```python
mask = np.zeros((5, 5), bool)
mask[2, 0:5] = True          # a horizontal bar
solve(mask)                  # [2.0, 2.0, 0.0]
```

## Ghi chú

Lỗi hay gặp nhất ở đây là nhầm hàng với cột: `np.nonzero` trả về `(rows, cols)`, tức là `(y, x)`.
