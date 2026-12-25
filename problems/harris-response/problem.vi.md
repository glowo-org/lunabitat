Góc (corner) là nơi ảnh thay đổi mạnh theo **hai** hướng; ở cạnh (edge), ảnh chỉ thay đổi theo một hướng. **Bộ phát hiện góc Harris (Harris detector)** phân biệt hai trường hợp này bằng một con số $R$ cho mỗi điểm ảnh. Một điểm ảnh chỉ có một gradient, nên nếu xét riêng nó thì không thấy được khác biệt; phải nhìn cả một cửa sổ (window) nhỏ quanh nó.

1. Tính [gradient](concept:image-gradients) $I_x$ và $I_y$ đúng như trong *Sobel Gradient Magnitude*: tương quan chéo (cross-correlation), replicate padding, kernel có các hàng $(-1, 0, 1)$, $(-2, 0, 2)$, $(-1, 0, 1)$ cho $I_x$ và chuyển vị (transpose) của nó cho $I_y$.
2. Cộng $I_x^2$, $I_y^2$ và $I_x \cdot I_y$ trên cửa sổ $3 \times 3$ quanh mỗi điểm ảnh; vị trí nào của cửa sổ nằm ngoài ảnh thì tính là 0. Gọi các tổng này là $S_{xx}$, $S_{yy}$, $S_{xy}$.
3. Đáp ứng (response) là

$$
R = S_{xx} \cdot S_{yy} - S_{xy}^2 - k \cdot (S_{xx} + S_{yy})^2
$$

![Gradient trong ba cửa sổ (màu tím), và $R$ khi $k = 0.05$. Cạnh và góc có $S_{xx}$ và $S_{yy}$ gần như nhau, nhưng chỉ ở góc các mũi tên mới khác hướng nhau.](figure:flat_edge_corner)

Ba tổng này là các phần tử của [tensor cấu trúc (structure tensor)](concept:structure-tensor) của cửa sổ. Định thức (determinant) của nó, $S_{xx} \cdot S_{yy} - S_{xy}^2$, bằng 0 khi mọi gradient nằm trên cùng một đường thẳng, và lớn khi gradient mạnh theo hai hướng. Vết (trace) của nó, $S_{xx} + S_{yy}$, gộp mức thay đổi theo mọi hướng; số hạng chứa $k$ kéo $R$ ở cạnh xuống dưới 0.

Vì vậy $R$ dương và lớn ở góc, âm ở cạnh, và $R \approx 0$ ở vùng phẳng. Nếu không cộng trên cửa sổ, định thức sẽ bằng đúng 0 tại mọi điểm ảnh.

## Nhiệm vụ

```python
def solve(image: np.ndarray, k: float) -> np.ndarray
```

- `image` có kích thước `(H, W)`, giá trị trong $[0, 1]$, $1 \le H, W \le 1024$; $0.04 \le k \le 0.06$.
- Trả về đáp ứng $R$, kích thước `(H, W)`.

## Ví dụ

```python
image = np.zeros((7, 7)); image[3:, 3:] = 1.0     # one corner at (3, 3)
R = solve(image, 0.05)
np.unravel_index(R.argmax(), R.shape)             # near (3, 3)
```
