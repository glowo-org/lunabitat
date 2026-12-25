**Phân vùng ngữ nghĩa (semantic segmentation)** gán cho mỗi điểm ảnh một lớp. Tỉ lệ điểm ảnh đoán đúng không phải là thước đo tốt: một mô hình không nhận ra người đi bộ nào vẫn có thể đoán đúng 99% số điểm ảnh. Vì vậy, người ta chấm mô hình bằng **IoU của từng lớp**: với lớp $c$, lấy số điểm ảnh mà cả dự đoán lẫn nhãn thật (ground truth) đều là $c$, chia cho số điểm ảnh mà ít nhất một trong hai bên là $c$. Lấy trung bình trên các lớp thì được mIoU quen thuộc, trong đó một lớp nhỏ cũng được tính ngang với một lớp lớn.

$$
\mathrm{IoU}_c = \frac{\left|\, \texttt{pred} = c \text{ and } \texttt{gt} = c \,\right|}{\left|\, \texttt{pred} = c \text{ or } \texttt{gt} = c \,\right|}
$$

![Lớp 0 trong phần Ví dụ: một điểm ảnh là 0 ở cả hai bản đồ, ba điểm ảnh là 0 ở ít nhất một bản đồ. Ba điểm ảnh còn lại cũng được đoán đúng, nhưng chúng thuộc lớp 1 nên không được tính ở đây.](figure:one_class)

Một lớp không có mặt ở bản đồ nào thì không có gì để đoán sai: theo quy ước, IoU của nó bằng 1.

## Nhiệm vụ

```python
def solve(pred: np.ndarray, gt: np.ndarray, num_classes: int) -> np.ndarray
```

- `pred`, `gt` có cùng kích thước `(H, W)`, gồm các số nguyên trong $[0, \texttt{num\_classes})$, $1 \le H, W \le 2048$, $1 \le \texttt{num\_classes} \le 256$.
- Trả về một mảng kích thước `(num_classes,)` chứa IoU của các lớp.

## Ví dụ

```python
pred = np.array([[0, 0, 1], [1, 1, 1]])
gt   = np.array([[0, 1, 1], [1, 1, 0]])
solve(pred, gt, 3)   # [1/3, 3/5, 1.0]
```

## Ghi chú

Nếu cứ mỗi lớp lại duyệt hai bản đồ một lượt thì sẽ chậm khi có nhiều lớp. Chỉ cần một [ma trận nhầm lẫn (confusion matrix)](concept:confusion-matrix) của hai bản đồ là đủ để tính mọi phần giao và mọi phần hợp.
