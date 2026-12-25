Một bộ phân loại tuyến tính cắt không gian đầu vào bằng các đường thẳng, mà phần lớn các lớp (class) đáng phân biệt lại không nằm gọn như vậy. Mạng nào bạn sẽ gặp cũng giải quyết chuyện này bằng hai ý tưởng: đặt một **lớp ẩn (hidden layer)** có hàm phi tuyến vào giữa đầu vào và các điểm số, và huấn luyện mọi lớp của mạng cùng lúc bằng **lan truyền ngược (backpropagation)**, tức là áp dụng [quy tắc chuỗi (chain rule)](concept:multivariable-chain-rule) qua từng lớp của mạng, từ hàm mất mát (loss) ngược về trọng số đầu tiên. Từ nay PyTorch sẽ làm phần thứ hai thay bạn. Hãy tự tay làm một lần, trên mạng nhỏ nhất cần đến nó, và bạn sẽ biết `loss.backward()` làm gì.

Dữ liệu là các điểm trên mặt phẳng, mỗi điểm thuộc một trong $C$ lớp. Mỗi lớp là một nhánh của một hình xoắn ốc: nhánh nào cũng bắt đầu gần tâm, quấn 1¼ vòng xen giữa các nhánh khác rồi ra đến bán kính 1, và các điểm nằm rải rác sát quanh nhánh của mình. Đường thẳng không tách được các nhánh: hồi quy softmax (softmax regression) trên hai toạ độ chỉ đúng khoảng một nửa số điểm khi có 3 nhánh, và còn ít hơn khi có nhiều nhánh hơn. Hình vẽ của test mẫu cho thấy các vùng mà hồi quy softmax chia ra.

Mạng có $H$ nút ẩn (hidden unit). Các tham số là $W_1$ có kích thước `(2, H)`, $b_1$ có kích thước `(H,)`, $W_2$ có kích thước `(H, C)` và $b_2$ có kích thước `(C,)`. Với một điểm $x$ (hai số):

- lớp ẩn tính $a = x W_1 + b_1$ và $h = \max(a, 0)$, theo từng phần tử (**ReLU**): được $H$ số;
- lớp đầu ra tính các **điểm số (score)** $z = h W_2 + b_2$, mỗi lớp cần phân loại một điểm số; lớp được dự đoán là $\operatorname{argmax}(z)$;
- **softmax** biến các điểm số thành xác suất, $p[k] = \exp(z[k]) / \sum_j \exp(z[j])$, và mất mát **cross-entropy** của một điểm có lớp đúng là $y$ bằng $-\log p[y]$. Mất mát của một tập điểm là trung bình trên các điểm.

Bắt đầu từ các trọng số ngẫu nhiên, rồi qua từng bước, dịch cả bốn mảng [một chút ngược hướng gradient](concept:stochastic-gradient-descent) của hàm mất mát. Để có các gradient, hãy đi ngược lượt tính xuôi (forward pass), mỗi lần một dòng. Mỗi dòng nhận gradient theo đầu ra của nó và cho ra hai gradient: một theo các tham số của nó, dùng để cập nhật chúng, và một theo đầu vào của nó, chuyển cho dòng đứng trước. (Dòng không có tham số, như ReLU, chỉ cho ra gradient thứ hai.) Gradient theo một mảng thì có cùng kích thước với mảng đó. Hãy tự tìm công thức của bốn gradient và viết vòng lặp huấn luyện.

![Điểm trong Ví dụ ở bên dưới: màu đen là các giá trị, màu cam là gradient của mất mát $L$ theo từng giá trị đó, trên đường đi ngược về. Nút thứ ba đang tắt, nên không gì qua được ReLU của nó, theo cả hai chiều.](figure:network)

## Nhiệm vụ

```python
def solve(points: np.ndarray, labels: np.ndarray, classes: int, hidden: int) -> np.ndarray
```

- `points` có kích thước `(N, 2)`, dtype `float64`, với $N = 400 \cdot C$: mỗi lớp 400 điểm, đã xáo trộn. Mọi toạ độ nằm trong $[-1.2, 1.2]$.
- `labels` có kích thước `(N,)`: số thứ tự lớp của từng điểm, $0, \dots, C-1$.
- `classes` là $C$, $3 \le C \le 5$. `hidden` là $H$, số nút ẩn mà mạng của bạn phải có, $24 \le H \le 40$.
- Trả về các trọng số đã huấn luyện trong một mảng số thực có kích thước `(2H + H + HC + C,)`: lần lượt $W_1$, $b_1$, $W_2$ và $b_2$, mỗi mảng được trải phẳng (flatten) theo từng hàng, rồi nối tiếp nhau. Tức là `np.concatenate([W1.ravel(), b1, W2.ravel(), b2])`.

Chỉ có numpy để dùng.

## Cách chấm

Mỗi test có 2000 điểm kiểm tra được giấu đi, sinh ra theo cùng cách với các điểm huấn luyện của test đó. Bộ chấm tách mảng `w` của bạn ra và chạy mạng trên các điểm này:

```python
W1, b1 = w[:2*H].reshape(2, H), w[2*H:3*H]
W2, b2 = w[3*H:3*H + H*C].reshape(H, C), w[3*H + H*C:]
z = np.maximum(test_points @ W1 + b1, 0) @ W2 + b2
```

rồi lấy `argmax(z)` của từng hàng. Một test đạt khi ít nhất **97%** trong 2000 điểm được phân loại đúng. Có 3 test, với 3, 4 và 5 lớp, và 24, 32 và 40 nút ẩn. Mỗi test có hình xoắn ốc riêng: xoay đi một góc nào đó, quấn theo chiều này hoặc chiều kia, và số thứ tự lớp được chia lại cho các nhánh. `solve` có **60 giây** cho mỗi test: đây là mức cố định, dù lời giải mẫu chạy mất bao lâu.

File `.npz` của test mẫu có cả các điểm kiểm tra của test đó (`_test_points`, `_test_labels`), nên bạn đo được độ chính xác trước khi nộp.

## Ví dụ

Một điểm, ba nút ẩn, hai lớp: các con số để bạn đối chiếu một lượt tính xuôi và một lượt tính ngược.

```python
x  = [1.0, 2.0]                 # its true class is y = 1
W1 = [[0.5,  -1.0,  0.2],       b1 = [0.0, 0.5, 0.1]
      [0.25,  0.5, -0.4]]
W2 = [[ 1.0, -1.0],             b2 = [0.0, 0.0]
      [ 2.0,  1.0],
      [-3.0,  1.0]]

a = [1.0, 0.5, -0.5]     h = [1.0, 0.5, 0.0]     z = [2.0, -0.5]
p = [0.9241, 0.0759]     loss = 2.5789

dL/dW2 = [[0.9241, -0.9241],    dL/db2 = [0.9241, -0.9241]
          [0.4621, -0.4621],
          [0.0,     0.0   ]]
dL/dW1 = [[1.8483, 0.9241, 0.0],    dL/db1 = [1.8483, 0.9241, 0.0]
          [3.6966, 1.8483, 0.0]]
```

Nút ẩn thứ ba đang tắt với điểm này ($a = -0.5$). Nó không gửi gì đi tiếp, nên các trọng số đi ra từ nó có gradient bằng 0. Nó cũng không cho gì đi ngược qua, nên các trọng số đi vào nó cũng vậy.

## Ghi chú

- Đường đi ngược bắt đầu ở các điểm số: tại đó, gradient của mất mát của một điểm là $p - \operatorname{onehot}(y)$, giống như trong hồi quy softmax.
- **Kiểm tra các gradient trước khi huấn luyện**, bằng [sai phân hữu hạn (finite differences)](concept:finite-difference-check): hai bên phải khớp nhau đến nhiều chữ số. Một lượt tính ngược hơi sai vẫn làm mất mát giảm được một thời gian, nên nhìn đường cong mất mát bạn sẽ không nhận ra.
- Hồi quy softmax có thể bắt đầu từ các số 0. Mạng này thì không: hãy thử tính bốn gradient khi mọi trọng số bằng 0. Ngoài ra, hai nút ẩn bắt đầu giống hệt nhau thì sẽ giống nhau mãi.
- `exp` bị tràn số (overflow) khi điểm số lớn; softmax không đổi khi bạn trừ cùng một số khỏi mọi điểm số của một điểm. Nếu mất mát vẫn thành `nan`, hãy xem lại tốc độ học (learning rate), và xem gradient của bạn là trung bình hay là tổng trên lô (batch).
- Hàm mất mát này có những đoạn gần như đi ngang (plateau). Khi các gradient đã qua được bước kiểm tra ở trên, một mạng kẹt ở 90 hay 96% thường là do huấn luyện chưa đủ, chứ không phải do sai. Các lô nhỏ ngẫu nhiên, tốc độ học giảm dần về cuối và vài chục nghìn bước là đủ; thêm momentum thì càng tốt. Lời giải mẫu huấn luyện chưa đến một giây cho mỗi test trên máy tính để bàn và đạt 99%.
- Đừng dùng weight decay: hàm mất mát ở trên không có nó, và chỉ cần mức 1e-3 cũng đã giữ mạng này ở gần 90%.
- Trang kết quả vẽ các vùng mà mạng của bạn chia ra, và đường thẳng nơi mỗi nút ẩn bắt đầu bật. Ranh giới giữa hai vùng chỉ có thể gấp khúc ở chỗ nó cắt một trong các đường đó.
