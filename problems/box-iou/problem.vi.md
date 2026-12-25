**IoU** (Intersection over Union) cho biết hai hộp chồng lên nhau nhiều đến đâu: lấy diện tích phần giao (intersection) chia cho diện tích phần hợp (union). Nó đi từ 0, khi hai hộp không có phần chung, đến 1, khi hai hộp trùng khít. Cả bài toán phát hiện vật (object detection) dựa vào con số này: để chấm các hộp dự đoán, để ghép chúng với nhãn, và để tìm ra những hộp trùng lặp (NMS).

Mỗi hộp là $[x_1, y_1, x_2, y_2]$ với $x_1 \le x_2$ và $y_1 \le y_2$ (toạ độ của góc trên bên trái và góc dưới bên phải, là các số thực). Diện tích của hộp là $(x_2 - x_1)(y_2 - y_1)$.

![Hai cặp hộp trong phần Ví dụ. Bên trái, diện tích phần chung (xanh lá) chia cho diện tích mà cả hai hộp cùng phủ (tím). Bên phải, hai hộp cách nhau một khoảng: cả hai cạnh của "phần giao" đều ra $-3$.](figure:one_seventh)

## Nhiệm vụ

```python
def solve(a: np.ndarray, b: np.ndarray) -> np.ndarray
```

- `a` có kích thước `(N, 4)`, `b` có kích thước `(M, 4)`, $1 \le N, M \le 2000$.
- Trả về một mảng kích thước `(N, M)`, trong đó phần tử `[i, j]` là IoU của `a[i]` và `b[j]`.
- Nếu phần hợp có diện tích bằng 0 thì IoU bằng 0.

## Ví dụ

```python
a = np.array([[0, 0, 2, 2]])
b = np.array([[1, 1, 3, 3], [5, 5, 6, 6]])
solve(a, b)  # [[0.142857..., 0.0]]  (intersection 1, union 7)
```

## Ghi chú

Khi hai hộp không chồng lên nhau, bề rộng hoặc chiều cao của "phần giao" tính ra số âm. Nếu cả hai cùng âm thì tích của chúng lại dương, như thể hai hộp có chồng lên nhau. Với $N$ và $M$ lên tới 2000, hai vòng lặp Python quá chậm: hãy dùng [broadcasting](concept:broadcasting) của numpy.
