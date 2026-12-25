Sau khi lấy ngưỡng (threshold), việc tiếp theo gần như luôn là "tìm các mảnh rời nhau (blob)". Mặt nạ (mask) chỉ cho biết điểm ảnh nào là tiền cảnh (foreground), chứ không cho biết những điểm ảnh nào thuộc cùng một mảnh. Muốn đếm các mảnh, hay đo từng mảnh, trước hết phải tách được chúng ra.

Hãy gán nhãn cho mọi **thành phần liên thông theo 4 hướng (4-connected component)** của tiền cảnh. Hai điểm ảnh tiền cảnh thuộc cùng một thành phần nếu có thể đi từ điểm này đến điểm kia mà chỉ qua các điểm ảnh tiền cảnh, mỗi bước đi lên, xuống, sang trái hoặc sang phải. Không được bước chéo qua góc.

- Điểm ảnh nền (background) có nhãn 0.
- Các thành phần có nhãn $1, 2, \dots, K$, theo thứ tự gặp **điểm ảnh đầu tiên** của chúng khi duyệt ảnh từng hàng từ trên xuống, trong mỗi hàng từ trái sang phải (raster order).

![Nhãn của Ví dụ bên dưới, điểm ảnh đầu tiên của mỗi thành phần được viền đậm. Thành phần 2 và 4 chỉ chạm nhau ở góc được khoanh tròn, nên chúng tách rời nhau.](figure:labels)

## Nhiệm vụ

```python
def solve(mask: np.ndarray) -> np.ndarray
```

- `mask` có kích thước `(H, W)`, dtype `bool`, $1 \le H, W \le 512$.
- Trả về một mảng số nguyên kích thước `(H, W)` chứa các nhãn.

## Ví dụ

```python
mask = np.array([[1, 1, 0, 1],
                 [0, 0, 0, 1],
                 [1, 0, 1, 0]], bool)
solve(mask)
# [[1, 1, 0, 2],
#  [0, 0, 0, 2],
#  [3, 0, 4, 0]]      (the diagonal neighbours 2 and 4 are not connected)
```

## Ghi chú

[Tìm kiếm theo chiều rộng (breadth-first search)](concept:breadth-first-search) từ một điểm ảnh của một thành phần sẽ tìm ra mọi điểm ảnh còn lại của nó. Hãy dùng `collections.deque` làm hàng đợi (queue), và lưu các nhãn trong một list của các list trong Python nếu thấy truy cập từng điểm ảnh bằng numpy quá chậm.
