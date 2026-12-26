**Ảnh tích phân (integral image)**, còn gọi là summed-area table, là một bảng mà mỗi ô lưu tổng của mọi thứ nằm phía trên và bên trái nó. Dựng bảng này một lần, rồi muốn biết tổng của bất kỳ hình chữ nhật nào, dù lớn đến đâu, cũng chỉ cần đọc bốn giá trị trong bảng. Đây là mẹo đứng sau bộ lọc hộp (box filter), cách khớp mẫu (template matching) nhanh và bộ phát hiện khuôn mặt Viola–Jones.

Hãy dựng bảng $S$ có thêm một hàng số 0 ở trên cùng và một cột số 0 ở ngoài cùng bên trái, sao cho

$$
S[y, x] = \sum_{i=0}^{y-1} \sum_{j=0}^{x-1} \texttt{image}[i, j] \qquad \text{với } 0 \le y \le H,\ 0 \le x \le W
$$

Nói cách khác, $S[y, x]$ là tổng của `image[:y, :x]`: hàng $y$ và cột $x$ của ảnh không được tính vào.

![Ví dụ bên dưới. Ô xanh lá của bảng, ở $y = 1$, $x = 2$, là tổng của các điểm ảnh xanh dương: $1 + 2 = 3$. Các số 0 trên nền xám là hàng và cột thêm vào.](figure:one_entry)

## Nhiệm vụ

```python
def solve(image: np.ndarray) -> np.ndarray
```

- `image` có kích thước `(H, W)`, giá trị trong $[0, 1]$ (ở Ví dụ là các số nguyên nhỏ), $1 \le H, W \le 2048$.
- Trả về bảng kích thước `(H + 1, W + 1)`.

## Ví dụ

```python
image = np.array([[1, 2], [3, 4]], float)
solve(image)
# [[0, 0, 0],
#  [0, 1, 3],
#  [0, 4, 10]]
```

## Ghi chú

Bảng này là một [tổng tích luỹ hai chiều (2D prefix sum)](concept:integral-images). Dùng vòng lặp Python qua từng điểm ảnh thì quá chậm với những ảnh lớn nhất. Tiếp theo, hãy dùng bảng này trong *Rectangle Sums* và *Box Filter in Linear Time*.
