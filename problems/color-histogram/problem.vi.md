**Biểu đồ tần suất màu (colour histogram)** mô tả một bức ảnh bằng cách đếm: trong mỗi kênh có những giá trị nào, mỗi giá trị xuất hiện bao nhiêu lần, bất kể ở đâu trong ảnh. Đây là một trong những bộ mô tả ảnh (image descriptor) lâu đời nhất: thô sơ, nhưng đủ để tìm những bức ảnh giống nhau hoặc bám theo một vật nhờ màu của nó.

Hãy chia mỗi kênh trong ba kênh thành `bins` khoảng (bin) bằng nhau rồi đếm số điểm ảnh rơi vào từng khoảng. Giá trị `v` (0–255) rơi vào khoảng `v * bins // 256`.

![Hai bức ảnh gồm cùng 25 điểm ảnh, đếm với 4 khoảng. Mỗi điểm ảnh góp một ô vuông mang màu của nó vào từng biểu đồ, dù nó nằm ở đâu, nên hai bức ảnh có chung ba biểu đồ này.](figure:same_counts)

## Nhiệm vụ

```python
def solve(image: np.ndarray, bins: int) -> np.ndarray
```

- `image` có kích thước `(H, W, 3)`, dtype `uint8`, $1 \le H, W \le 2048$; $1 \le \texttt{bins} \le 256$.
- Trả về một mảng số nguyên kích thước `(3, bins)`: hàng $c$ là biểu đồ của kênh $c$.

## Ví dụ

```python
image = np.array([[[0, 128, 255], [64, 128, 200]]], np.uint8)
solve(image, 4)
# [[1, 1, 0, 0],    channel 0: 0 → bin 0, 64 → bin 1
#  [0, 0, 2, 0],    channel 1: 128 → bin 2, twice
#  [0, 0, 0, 2]]    channel 2: 255 and 200 → bin 3
```

## Ghi chú

`bins` không nhất thiết là ước của 256: với `bins = 3`, các khoảng chứa lần lượt 86, 85 và 85 giá trị. Hãy dùng công thức ở trên, đừng dùng một độ rộng cố định cho mọi khoảng.

Số khoảng có thể lên tới 256, nên duyệt lại cả ảnh cho từng khoảng thì quá chậm. Chỉ một phép [cộng dồn theo chỉ số (scatter-add)](concept:grouped-reductions) là đếm xong cả một kênh.
