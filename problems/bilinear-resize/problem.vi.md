Đổi kích thước một ảnh là hỏi, với từng điểm ảnh của ảnh ra: "điểm ảnh này đến từ đâu trong ảnh vào?" Câu trả lời thường nằm giữa bốn điểm ảnh của ảnh vào. **Nội suy song tuyến tính (bilinear interpolation)** trộn bốn điểm ảnh này, điểm nào càng gần thì càng được tính nhiều.

![Điểm ảnh $(1, 3)$ của ảnh ra đến từ $y = 0.4$, $x = 2.3$ trong ảnh vào. Trong bốn điểm ảnh quanh vị trí đó, mỗi điểm có trọng số bằng diện tích phần cùng màu với nó, nằm ở phía bên kia vị trí này.](figure:four_weights)

Bài này dùng quy ước [tâm lệch nửa điểm ảnh (half-pixel centre)](concept:image-resizing), như `INTER_LINEAR` của OpenCV và `align_corners=False` của PyTorch. Với ảnh vào kích thước `(H, W)` và ảnh ra kích thước `(out_h, out_w)`, điểm ảnh $(i, j)$ của ảnh ra ứng với vị trí sau trong ảnh vào:

$$
y = \operatorname{clip}\!\left(\frac{(i + 0.5)\,H}{\texttt{out\_h}} - 0.5,\ 0,\ H - 1\right)
$$

$$
x = \operatorname{clip}\!\left(\frac{(j + 0.5)\,W}{\texttt{out\_w}} - 0.5,\ 0,\ W - 1\right)
$$

Với $y_0 = \lfloor y \rfloor$, $y_1 = \min(y_0 + 1, H - 1)$, $f_y = y - y_0$ (tương tự cho $x$, với $W$), giá trị ở ảnh ra được trộn từ bốn điểm ảnh của ảnh vào $I$:

$$
(1 - f_y)(1 - f_x)\, I[y_0, x_0] + (1 - f_y)\, f_x\, I[y_0, x_1] + f_y (1 - f_x)\, I[y_1, x_0] + f_y f_x\, I[y_1, x_1]
$$

Trong hình, $f_y = 0.4$ và $f_x = 0.3$, nên $I[y_0, x_0]$ có trọng số $0.6 \cdot 0.7 = 0.42$.

## Nhiệm vụ

```python
def solve(image: np.ndarray, out_h: int, out_w: int) -> np.ndarray
```

- `image` có kích thước `(H, W)`, giá trị thực, $1 \le H, W \le 1024$; $1 \le \texttt{out\_h}, \texttt{out\_w} \le 2048$.
- Trả về một mảng `(out_h, out_w)`.

## Ví dụ

```python
image = np.array([[0, 10]], float)
solve(image, 1, 4)  # [[0, 2.5, 7.5, 10]]
```

## Ghi chú

Một quy ước phổ biến khác, `align_corners=True`, đặt các điểm ảnh ở góc của ảnh ra trùng khít với các điểm ảnh ở góc của ảnh vào. Với bài này, nó cho kết quả khác. Vì sao phần lớn thư viện mặc định dùng tâm lệch nửa điểm ảnh?
