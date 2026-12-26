---
title: Khoảng hở trong code
---
Bây giờ hãy lấy đường cong $e^u$ ở gần $u = 0$. Tại đó, giá trị của nó là 1 và độ dốc (slope) của nó là 1, nên đường thẳng của nó là $1 + u$. Khoảng hở (gap) giữa đường cong và đường thẳng là

$$
g(u) = e^u - 1 - u
$$

![Đường cong, đường thẳng của nó tại 0, và khoảng hở giữa hai đường.](figure:the_gap)

Người ta dùng khoảng hở này để theo dõi một mô hình ngôn ngữ (language model) trong lúc nó được tinh chỉnh bằng phần thưởng (reward). Việc huấn luyện làm thay đổi khả năng của từng từ. Với mỗi từ trong các câu trả lời của mô hình, lấy $u = \ln\frac{\text{xác suất mới}}{\text{xác suất cũ}}$. Khi không có gì thay đổi, $u$ bằng 0, và khoảng hở cũng vậy. Ngoài ra thì khoảng hở luôn dương. Trung bình của nó trên nhiều từ cho biết mô hình đã đi xa bao nhiêu so với chỗ cũ, và một số chương trình ngừng huấn luyện trên các câu trả lời này khi nó quá lớn.

Một bước huấn luyện nhỏ chỉ làm mô hình thay đổi rất ít, nên phần lớn các $u$ gần bằng 0. Ở đó công thức cho kết quả sai:

```python
u = 1e-8
np.exp(u) - 1 - u    # -6.07747099184471e-17
```

Khoảng hở không thể nhỏ hơn 0. float64 chỉ giữ [khoảng 16 chữ số](concept:float-precision) của một số. Ở đây $e^u$ gần bằng 1, và khoảng hở chỉ bắt đầu sau các chữ số đó.

Hãy viết một hàm tính đúng khoảng hở với mọi $u$.

## Nhiệm vụ

```python
def solve(u: np.ndarray) -> np.ndarray
```

- `u` là một mảng float64 có shape `(N,)`, với $1 \le N \le 10^6$. Mỗi giá trị bằng 0, hoặc $10^{-30} \le |u| \le 700$.
- Trả về một mảng float64 có shape `(N,)`: khoảng hở $e^u - 1 - u$ của từng giá trị, theo cùng thứ tự.
- Các test lớn nhất có một triệu giá trị, nên hãy tính trên cả mảng.

## Cách chấm

Mỗi giá trị phải có ít nhất mười chữ số đúng: gọi $g$ là khoảng hở thật, giá trị của bạn được sai lệch không quá $10^{-10} \cdot g$. Với $u = 0$, nó phải đúng bằng 0.

Để theo dõi một mô hình thì ít chữ số hơn cũng đủ. Nhưng một hàm được nhiều chương trình gọi thì phải đúng cho tất cả các chương trình đó.

## Ví dụ

```python
solve(np.array([1.0, -1.0, 0.1, 0.0]))
# [0.71828183 0.36787944 0.00517092 0.        ]
```

Số thứ nhất là $e - 2$, và số thứ hai là $\frac{1}{e}$.

<!-- hints -->
Gần $0$: sau đường thẳng là những số hạng nào?

<!-- hint -->
Cách $0$ bao xa thì còn tin được các số hạng đó?

<!-- hint -->
Còn công thức: gần $0$ đến đâu thì vẫn tin được?
<!-- /hints -->
