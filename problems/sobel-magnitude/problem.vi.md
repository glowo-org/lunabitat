Cạnh (edge) là nơi độ sáng thay đổi nhanh, và nhiều phương pháp thị giác máy tính bắt đầu bằng việc tìm cạnh. Toán tử **Sobel** đo mức thay đổi quanh mỗi điểm ảnh bằng hai [kernel](concept:cross-correlation) $3 \times 3$:

$$
G_x = \begin{bmatrix} -1 & 0 & 1 \\ -2 & 0 & 2 \\ -1 & 0 & 1 \end{bmatrix} \qquad G_y = \begin{bmatrix} -1 & -2 & -1 \\ 0 & 0 & 0 \\ 1 & 2 & 1 \end{bmatrix}
$$

Tại mỗi điểm ảnh, $G_x$ cho $g_x$, tức bên phải trừ bên trái, còn $G_y$ cho $g_y$, tức hàng dưới trừ hàng trên. Nếu chỉ dùng một trong hai thì sẽ bỏ sót cạnh: $g_x$ bằng 0 ở cạnh ngang, $g_y$ bằng 0 ở cạnh dọc. **Độ lớn gradient (gradient magnitude)** gộp hai số thành một, cho biết cạnh mạnh đến đâu, dù cạnh chạy theo hướng nào:

$$
\sqrt{g_x^2 + g_y^2}
$$

![Ba cạnh giữa vùng tối (0) và vùng sáng (1), đo tại điểm ảnh chính giữa: $g_x$ màu xanh dương, $g_y$ màu cam. Ở cạnh xiên, mỗi số riêng lẻ chỉ bằng 3; gộp lại (xanh lá) được 4.2.](figure:which_kernel_answers)

Áp dụng mỗi kernel theo kiểu **tương quan chéo (cross-correlation)** (không lật kernel, như trong `conv2d-same`), nhưng điểm ảnh nằm ngoài ảnh lấy giá trị của **điểm ảnh gần nhất trên biên** (replicate padding), không phải 0.

## Nhiệm vụ

```python
def solve(image: np.ndarray) -> np.ndarray
```

- `image` có kích thước `(H, W)`, giá trị thực, $1 \le H, W \le 1024$.
- Trả về độ lớn gradient, kích thước `(H, W)`.

## Ví dụ

```python
image = np.array([[0, 0, 1, 1]] * 3, float)
solve(image)  # [[0, 4, 4, 0]] * 3
```

## Ghi chú

Vì sao lại dùng replicate padding? Hãy thử zero padding (coi mọi điểm ảnh nằm ngoài ảnh là 0) trên một ảnh sáng đều và xem điều gì xảy ra dọc theo biên.
