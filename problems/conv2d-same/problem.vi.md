Cái mà thị giác máy tính và học sâu gọi là "tích chập (convolution)" thật ra là **tương quan chéo (cross-correlation)**: trượt một bảng trọng số nhỏ, gọi là **kernel**, trên ảnh, nhân từng cặp phần tử nằm chồng lên nhau rồi cộng lại, và **không lật kernel**. Đây là phép tính bên trong mọi lớp Conv của một CNN.

Với ảnh $I$ kích thước `(H, W)` và kernel $K$ kích thước `(k, k)`, $k$ lẻ, đặt $r = \lfloor k / 2 \rfloor$:

$$
\texttt{out}[y, x] = \sum_{d_y=0}^{k-1} \sum_{d_x=0}^{k-1} K[d_y, d_x] \cdot I[y + d_y - r,\ x + d_x - r]
$$

Điểm ảnh nằm ngoài ảnh được coi là 0 (zero padding), nên ảnh ra có cùng kích thước với ảnh vào.

![Một điểm ảnh của ảnh ra, ở biên trái: $6 + 1 + 2 - 5 - 1 + 4 = 7$. Kernel được đặt nguyên như vậy lên cửa sổ màu tím, không lật. Các ô xám nằm ngoài ảnh và được coi là 0.](figure:one_pixel)

## Nhiệm vụ

```python
def solve(image: np.ndarray, kernel: np.ndarray) -> np.ndarray
```

- `image` có kích thước `(H, W)`, giá trị thực, $1 \le H, W \le 512$. `kernel` có kích thước `(k, k)`, $k$ lẻ, $1 \le k \le 9$.
- Trả về một mảng `(H, W)`.

## Ví dụ

```python
image = np.array([[1, 2], [3, 4]], float)
kernel = np.array([[0, 0, 0], [0, 0, 1], [0, 0, 0]], float)
solve(image, kernel)  # [[2, 0], [4, 0]]: each pixel takes the value of its right neighbour
```

## Ghi chú

Bốn vòng lặp lồng nhau thì quá chậm với ảnh 512×512, và gọi NumPy một lần cho mỗi điểm ảnh cũng chậm. [Lát cắt lệch (shifted slices)](concept:shifted-slices) tránh được cả hai.
