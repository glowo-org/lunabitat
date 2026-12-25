Sau khi [gán nhãn các thành phần liên thông (connected components)](concept:connected-components), thường ta cần **hộp bao (bounding box)** của từng thành phần: để cắt nó ra khỏi ảnh, để lọc theo kích thước, hoặc để báo đã phát hiện một vật. Một ảnh có thể chứa hàng nghìn thành phần, nên hãy đo tất cả chỉ trong **một lượt duyệt** qua các điểm ảnh.

Nhãn 0 là nền (background); các nhãn còn lại đúng bằng $1, \dots, K$ (nhãn nào cũng xuất hiện ít nhất một lần). Hộp bao của nhãn $k$ là $[x_0, y_0, x_1, y_1]$: cột nhỏ nhất và hàng nhỏ nhất có chứa nhãn đó, rồi đến cột lớn nhất và hàng lớn nhất, **tính cả hai đầu (inclusive)**.

![Hai hộp bao trong phần Ví dụ, với tên của các điểm ảnh ở góc. Hộp của nhãn 2 chứa cả một điểm ảnh nền.](figure:boxes)

## Nhiệm vụ

```python
def solve(labels: np.ndarray) -> np.ndarray
```

- `labels` có kích thước `(H, W)`, gồm các số nguyên không âm, $1 \le H, W \le 2048$, $1 \le K \le 20\,000$.
- Trả về một mảng số nguyên kích thước `(K, 4)`; hàng $k - 1$ là hộp bao của nhãn $k$.

## Ví dụ

```python
labels = np.array([[1, 1, 0],
                   [0, 2, 2],
                   [0, 0, 2]])
solve(labels)   # [[0, 0, 1, 0],
                #  [1, 1, 2, 2]]
```

## Ghi chú

Duyệt lại cả ảnh cho từng nhãn (`labels == k`) là $K$ lượt: với 20 000 nhãn thì quá chậm. Chỉ cần một lượt, với một phép [cộng dồn theo chỉ số (scatter-add)](concept:grouped-reductions), nhưng thay vì cộng thì giữ lại giá trị nhỏ nhất và lớn nhất.
