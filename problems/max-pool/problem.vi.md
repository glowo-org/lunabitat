**Phép gộp lấy giá trị lớn nhất (max pooling)** thu nhỏ một bản đồ đặc trưng (feature map): trong mỗi cửa sổ, nó chỉ giữ lại phản hồi mạnh nhất. Nhờ nó, các CNN kinh điển bớt được khối lượng tính toán và có được phần nào tính **bất biến với phép tịnh tiến (translation invariance)**: bản đồ nhỏ hơn ít phụ thuộc hơn vào vị trí chính xác của một phản hồi.

![Mỗi cửa sổ $2 \times 2$ mang một màu và giữ lại giá trị lớn nhất của nó. Ở bên phải, các giá trị đã dời đi một điểm ảnh mà đầu ra vẫn như cũ, vì hai đỉnh 9 và 7 vẫn nằm trong cửa sổ của mình.](figure:moved)

Với cửa sổ cỡ $k$ và bước trượt (stride) $s$ (trong hình cả hai đều bằng 2), điểm ảnh $(i, j)$ của đầu ra là giá trị lớn nhất của `x[i·s : i·s + k, j·s : j·s + k]`. Chỉ dùng những cửa sổ nằm trọn trong đầu vào, nên đầu ra có $\lfloor (H - k) / s \rfloor + 1$ hàng và $\lfloor (W - k) / s \rfloor + 1$ cột.

## Nhiệm vụ

```python
def solve(x: np.ndarray, k: int, s: int) -> np.ndarray
```

- `x` có kích thước `(H, W)`, giá trị thực, $1 \le H, W \le 2048$; $1 \le k \le \min(H, W, 5)$, $1 \le s \le 8$.
- Trả về mảng sau khi gộp.

## Ví dụ

```python
x = np.array([[1, 2, 3, 4],
              [5, 6, 7, 8],
              [9, 1, 2, 3]], float)
solve(x, 2, 2)   # [[6, 8]]       (the last row does not fill a window)
solve(x, 2, 1)   # [[6, 7, 8],
                 #  [9, 7, 8]]
```

## Ghi chú

Lấy giá trị lớn nhất của từng cửa sổ một thì quá chậm: có thể có đến hàng triệu cửa sổ. Có cách đọc mọi [cửa sổ trượt (sliding windows)](concept:sliding-window-views) cùng một lúc.
