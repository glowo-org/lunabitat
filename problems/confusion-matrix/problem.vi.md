Độ chính xác (accuracy) cho biết mô hình phân loại đoán đúng bao nhiêu phần trăm, nhưng không cho biết nó sai ở đâu. **Ma trận nhầm lẫn (confusion matrix)** cho thấy mô hình nhầm những lớp nào với nhau, và nhầm bao nhiêu lần. Precision, recall và IoU của từng lớp đều được tính từ ma trận này.

$M[i, j]$ là số mẫu thuộc lớp thật $i$ được đoán là lớp $j$: hàng là lớp thật, cột là lớp dự đoán. Đường chéo chứa các dự đoán đúng; mỗi ô còn lại đếm một kiểu nhầm.

![Ví dụ bên dưới: mỗi mẫu cộng 1 vào một ô. Mẫu $e$ thuộc lớp 2 nhưng bị đoán là lớp 0, nên được đếm ở hàng 2, cột 0.](figure:pairs)

## Nhiệm vụ

```python
def solve(y_true: np.ndarray, y_pred: np.ndarray, num_classes: int) -> np.ndarray
```

- `y_true`, `y_pred` có kích thước `(N,)`, gồm các số nguyên trong $[0, \texttt{num\_classes})$, $1 \le N \le 5\,000\,000$, $1 \le \texttt{num\_classes} \le 1000$.
- Trả về một mảng số nguyên kích thước `(num_classes, num_classes)`.

## Ví dụ

```python
solve(np.array([0, 0, 1, 2, 2]), np.array([0, 1, 1, 2, 0]), 3)
# [[1, 1, 0],
#  [0, 1, 0],
#  [1, 0, 1]]
```

## Ghi chú

Dùng vòng lặp Python qua năm triệu mẫu thì quá chậm. Một phép [cộng dồn theo chỉ số (scatter-add)](concept:grouped-reductions) đếm được mọi cặp; một cặp có thể xuất hiện nhiều lần, và lần nào cũng phải được đếm.
