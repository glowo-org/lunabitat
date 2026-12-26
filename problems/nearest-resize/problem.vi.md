Cách đơn giản nhất để đổi kích thước ảnh: mỗi điểm ảnh ra chép lại điểm ảnh vào mà **tâm** của nó rơi vào. Cách này nhanh, làm ảnh bị vỡ khối, nhưng vẫn là cách nên dùng cho mặt nạ nhãn (label mask), vì trung bình của hai số thứ tự lớp chẳng có nghĩa gì.

Để thấy tâm rơi vào đâu, hãy vẽ ảnh vào và ảnh ra dài bằng nhau rồi dóng thẳng từ bên này sang bên kia:

![Ví dụ ở bên dưới. Mỗi chấm là tâm của một điểm ảnh ra, đường nối dẫn tới điểm ảnh mà nó chép. Ở cột, tâm ở giữa rơi đúng vào đường biên và lấy điểm ảnh nằm sau đường biên đó.](figure:centres)

Với các tâm lệch nửa điểm ảnh (half-pixel centre) như vậy, hàng $i$ trong `out_h` hàng của ảnh ra lấy từ hàng `src_i` của ảnh vào, với

```
src_i = ((2i + 1) * H) // (2 * out_h)
```

(phép chia nguyên), với cột cũng tương tự. Đây chính là $\lfloor (i + 0.5) \cdot H / \texttt{out\_h} \rfloor$, nhưng tính trên số nguyên nên không có sai số làm tròn. Nếu bỏ phần nửa điểm ảnh đi, `i * H // out_h` dùng mép trên của mỗi điểm ảnh ra thay vì tâm: cột trong hình sẽ thành 1, 1, 3.

## Nhiệm vụ

```python
def solve(image: np.ndarray, out_h: int, out_w: int) -> np.ndarray
```

- `image` có kích thước `(H, W)`, dtype là một kiểu số bất kỳ, $1 \le H, W \le 2048$; $1 \le \texttt{out\_h}, \texttt{out\_w} \le 4096$.
- Trả về một mảng `(out_h, out_w)` có cùng dtype; mọi giá trị phải khớp chính xác.

## Ví dụ

```python
image = np.array([[1, 2], [3, 4]])
solve(image, 3, 4)
# [[1, 1, 2, 2],
#  [3, 3, 4, 4],
#  [3, 3, 4, 4]]
```

## Ghi chú

Chỉ cần một mảng chỉ số hàng và một mảng chỉ số cột: [lấy phần tử bằng mảng chỉ số (fancy indexing)](concept:fancy-indexing) lo phần còn lại, không cần vòng lặp.
