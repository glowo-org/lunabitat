Với mỗi vật, mô hình phát hiện vật (object detector) thường trả về nhiều hộp chồng lên nhau, và mỗi hộp thừa bị tính là một dương tính giả (false positive). **NMS** (non-maximum suppression) nhằm để lại mỗi vật một hộp: giữ hộp tốt nhất, bỏ những hộp chồng lên nó quá nhiều, rồi làm tiếp với các hộp còn lại.

Thuật toán tham lam (greedy) thường dùng:

1. Xếp các hộp theo điểm tin cậy `scores`, cao nhất trước. Các hộp bằng điểm giữ nguyên thứ tự chỉ số (chỉ số nhỏ hơn đứng trước).
2. Lấy hộp đầu tiên chưa bị bỏ và giữ nó.
3. Bỏ mọi hộp còn lại có [IoU](concept:intersection-over-union) với hộp vừa giữ **lớn hơn hẳn** (strictly greater) `iou_threshold`.
4. Lặp lại từ bước 2 cho đến khi không còn hộp nào.

Hộp đã bị bỏ thì không loại hộp khác nữa.

![Hai vòng với ngưỡng 0.3, mỗi hộp gọi theo điểm của nó. Mỗi vòng giữ một hộp (xanh lá) và bỏ những hộp chồng lên nó quá nhiều (nét đứt); các hộp xanh dương còn chờ. Hộp 0.7 được giữ dù IoU của nó với hộp 0.8 là 0.33: hộp 0.8 đã bị bỏ từ trước.](figure:two_rounds)

Mỗi hộp là $[x_1, y_1, x_2, y_2]$ với $x_1 \le x_2$ và $y_1 \le y_2$ (toạ độ của góc trên bên trái và góc dưới bên phải, là các số thực), nên hộp rộng $x_2 - x_1$ và cao $y_2 - y_1$. Nếu phần hợp (union) có diện tích bằng 0 thì IoU bằng 0.

## Nhiệm vụ

```python
def solve(boxes: np.ndarray, scores: np.ndarray, iou_threshold: float) -> np.ndarray
```

- `boxes` có kích thước `(N, 4)`, `scores` có kích thước `(N,)`, $1 \le N \le 3000$, $0 \le \texttt{iou\_threshold} \le 1$.
- Trả về một mảng số nguyên gồm **chỉ số** của các hộp được giữ, theo thứ tự được giữ (điểm giảm dần).

## Ví dụ

```python
boxes = np.array([[0, 0, 10, 10], [1, 1, 11, 11], [20, 20, 30, 30]])
scores = np.array([0.9, 0.8, 0.7])
solve(boxes, scores, 0.5)  # [0, 2]  (IoU of boxes 0 and 1 is 81/119 > 0.5)
```

## Ghi chú

Để ý chữ "lớn hơn hẳn": hộp có IoU đúng bằng ngưỡng thì **không** bị bỏ.
