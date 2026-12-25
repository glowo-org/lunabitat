---
title: Tự viết hồi quy softmax
---
Một **bộ phân loại tuyến tính (linear classifier)** chấm điểm mỗi lớp bằng một tổng có trọng số của các điểm ảnh: mỗi lớp có một trọng số cho từng điểm ảnh, cộng thêm một bias. Lớp cuối của hầu hết các mạng nơ-ron ngày nay vẫn đúng là như vậy.

Trải phẳng ảnh lần lượt theo từng hàng thành một vectơ $x$ gồm $D$ số, rồi đưa về đoạn $[0, 1]$ (giá trị điểm ảnh / 255). Với trọng số $W$ kích thước `(D, 10)` và bias $b$ kích thước `(10,)`:

- các **điểm số (score)** là $z = x W + b$, mỗi lớp một số; lớp được dự đoán là $\operatorname{argmax}(z)$;
- **softmax** biến các điểm số thành xác suất: $p[k] = \exp(z[k]) / \sum_j \exp(z[j])$;
- mất mát (loss) **cross-entropy** của một ảnh có lớp đúng là $y$ bằng $-\log p[y]$, còn mất mát của cả tập huấn luyện là trung bình trên các ảnh của nó.

**Hồi quy softmax (softmax regression)** bắt đầu từ $W$ và $b$ nào đó (toàn số 0 cũng được), rồi dịch chúng từng bước, mỗi bước [một chút ngược hướng gradient](concept:stochastic-gradient-descent) của mất mát đó. Hãy tự tìm công thức của gradient và viết vòng lặp.

## Nhiệm vụ

```python
def solve(train_images: np.ndarray, train_labels: np.ndarray) -> np.ndarray
```

- `train_images` có kích thước `(N, 20, 20)`, kiểu `uint8`, với $N = 3000$: mỗi lớp 300 ảnh, đã xáo trộn. Ký hiệu nằm ở giữa ảnh, lệch nhiều nhất 1.5 điểm ảnh.
- `train_labels` có kích thước `(N,)`: số thứ tự lớp của từng ảnh, `0..9`.
- Trả về các trọng số đã huấn luyện trong một mảng số thực kích thước `(D + 1, 10)`, với $D = 400$: các hàng $0, \dots, D-1$ là $W$, hàng cuối là $b$.

Chỉ có thể dùng numpy.

## Cách chấm

Mỗi test có 2000 ảnh kiểm tra được giấu đi, vẽ theo cùng một cách với ảnh huấn luyện của test đó. Với mỗi ảnh, bộ chấm tính

```python
z = (image.reshape(D) / 255) @ weights[:D] + weights[D]
```

rồi lấy `argmax(z)`. Một test đạt khi đúng ít nhất **95%** trong 2000 ảnh. Có 3 test, và `solve` có **60 giây** cho mỗi test: giới hạn này cố định, không phụ thuộc vào thời gian chạy của lời giải mẫu.

Tệp `.npz` của test mẫu có cả các ảnh được giấu đi của test đó (`_test_images`, `_test_labels`), nên bạn có thể đo độ chính xác trước khi nộp.

## Ví dụ

Một ảnh, chỉ với ba lớp cho gọn, để bạn đối chiếu softmax và mất mát của mình:

```python
z = np.array([2.0, 1.0, 0.0])
p = softmax(z)          # [0.6652, 0.2447, 0.0900]
loss = -np.log(p[0])    # 0.4076, if the true class is 0
```

## Ghi chú

- Gradient của mất mát của một ảnh theo các điểm số của nó là $p - \operatorname{onehot}(y)$. Hãy tự chứng minh (viết $\log p[y]$ thành $z[y] - \log \sum_j \exp(z[j])$), rồi đưa nó ngược về $W$ và $b$ bằng [quy tắc chuỗi (chain rule)](concept:multivariable-chain-rule).
- `exp` bị tràn số (overflow) khi điểm số lớn. Softmax không đổi khi bạn trừ cùng một số khỏi mọi điểm số của một ảnh; hãy chọn số đó cho khéo.
- Các lô (batch) nhỏ, lấy ngẫu nhiên, cho bạn nhiều bước rẻ. Nếu độ chính xác dừng lại dưới ngưỡng, thỉnh thoảng hãy in mất mát ra: tốc độ học (learning rate) và số bước quan trọng hơn mọi mẹo hay.
- Trang kết quả vẽ mỗi cột của $W$ thành một ảnh 20×20, cùng những ảnh kiểm tra mà trọng số của bạn đoán sai.
