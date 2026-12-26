Bộ lọc trung bình (mean filter) làm nhoè nhiễu muối tiêu (salt-and-pepper noise: các điểm ảnh trắng hoặc đen nằm lẻ tẻ) ra xung quanh; **bộ lọc trung vị (median filter)** thì xoá được nhiễu này mà cạnh (edge) vẫn sắc. Nó lấy giá trị đứng giữa của mỗi cửa sổ: khi sắp xếp các giá trị, một điểm cực trị đơn lẻ luôn nằm ở một đầu, không bao giờ ở giữa.

![Một điểm muối (245) nằm sát một cạnh, $r = 1$. Trung bình làm nó loang ra và làm mờ cạnh; trung vị xoá nó và giữ nguyên cạnh.](figure:one_salt_pixel)

Hãy thay mỗi điểm ảnh bằng trung vị của cửa sổ $(2r+1) \times (2r+1)$ quanh nó. Điểm nằm ngoài ảnh lấy giá trị của điểm ảnh ở biên gần nó nhất, tức là [đệm lặp biên (replicate padding)](concept:boundary-handling). Số giá trị trong cửa sổ luôn lẻ, nên trung vị là một trong các giá trị đó.

## Nhiệm vụ

```python
def solve(image: np.ndarray, r: int) -> np.ndarray
```

- `image` có kích thước `(H, W)`, giá trị thực, $1 \le H, W \le 1024$; $r \in \{1, 2\}$.
- Trả về ảnh đã lọc, kích thước `(H, W)`.

## Ví dụ

```python
image = np.array([[1, 1, 1], [1, 9, 1], [1, 1, 1]], float)
solve(image, 1)  # all ones: the outlier is gone
```

## Ghi chú

Gọi `np.median` cho từng điểm ảnh một thì quá chậm với ảnh 1024×1024. Có cách đọc mọi [cửa sổ trượt (sliding windows)](concept:sliding-window-views) cùng một lúc.
