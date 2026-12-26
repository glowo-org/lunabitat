**Khớp mẫu (template matching)** là cách tìm một mảnh ảnh nhỏ trong một ảnh, chẳng hạn một nút bấm trong ảnh chụp màn hình. Trượt mảnh đó, gọi là **mẫu (template)**, trên ảnh và chấm điểm từng vị trí; mảnh ảnh cần tìm nhiều khả năng nằm ở vị trí có điểm số tốt nhất.

Điểm số đơn giản nhất là **tổng bình phương hiệu (sum of squared differences, SSD)** giữa mẫu và **cửa sổ (window)**, tức phần ảnh nằm dưới mẫu. Điểm số càng nhỏ càng tốt; bằng 0 là giống hệt mẫu.

![Mẫu (xanh dương) được đặt thử ở hai vị trí. Cửa sổ màu cam khớp kém; cửa sổ xanh lá gần như khớp, nên tổng nhỏ.](figure:two_places)

Khi điểm ảnh trên cùng bên trái của mẫu $T$ nằm ở hàng $y$, cột $x$ của ảnh $I$:

$$
\mathrm{ssd}[y, x] = \sum_{i < h,\ j < w} \left(I[y + i, x + j] - T[i, j]\right)^2
$$

với mọi vị trí mà mẫu nằm trọn trong ảnh, gọi là các vị trí hợp lệ (valid). Trong hình, $\mathrm{ssd}[0, 0] = 47$ và $\mathrm{ssd}[2, 3] = 3$.

## Nhiệm vụ

```python
def solve(image: np.ndarray, template: np.ndarray) -> np.ndarray
```

- `image` có kích thước `(H, W)`, `template` có kích thước `(h, w)` với $1 \le h \le H \le 512$, $1 \le w \le W \le 512$, giá trị trong $[0, 1]$. Ở Ví dụ là các số nguyên nhỏ, và nhiễu có thể đẩy một giá trị của mẫu ra ngoài khoảng này một chút.
- Trả về một mảng `(H − h + 1, W − w + 1)`.

## Ví dụ

```python
image = np.array([[0, 1, 2], [3, 4, 5]], float)
template = np.array([[4, 5]], float)
solve(image, template)  # [[32, 18], [2, 0]]
```

## Ghi chú

Tính riêng từng cửa sổ thì quá chậm: mẫu 256×256 trên ảnh 512×512 cần hơn bốn tỉ phép bình phương.

Khai triển bình phương: $\sum (I - T)^2 = \sum I^2 - 2 \cdot \sum I \cdot T + \sum T^2$. Số hạng đầu là một tổng trên hình chữ nhật ([ảnh tích phân (integral image)](concept:integral-images)), số hạng cuối là hằng số, còn số hạng giữa là một [tương quan chéo (cross-correlation)](concept:convolution-2d), được FFT tính cho mọi vị trí cùng một lúc ([định lý tích chập (convolution theorem)](concept:convolution-theorem)).
