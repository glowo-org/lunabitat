Căng một sợi dây thun quanh một hình rồi buông tay: đường viền mà sợi dây tạo thành là **bao lồi (convex hull)** của hình đó. Trong bài này, bạn tìm bao lồi của hình trong một mặt nạ nhị phân (binary mask).

So sánh một hình với bao lồi của nó là một cách mô tả hình dạng kinh điển. **Độ đặc (solidity)**, bằng diện tích hình ÷ diện tích bao lồi, gần 1 với hình tròn hay hình vuông, và thấp hơn nhiều với ngôi sao hay bàn tay xoè. Các khe hở giữa hình và bao lồi (convexity defects) là thứ mà các phương pháp cổ điển dùng để đếm ngón tay.

Coi mỗi điểm ảnh tiền cảnh (foreground) của mặt nạ là điểm $(x, y)$ ở tâm của nó: $x$ là chỉ số cột, $y$ là chỉ số hàng. Bao lồi của các điểm này là đa giác lồi nhỏ nhất chứa tất cả chúng. Các **đỉnh** của bao lồi là những điểm mà đường viền thật sự đổi hướng: một điểm nằm trên cạnh, ở giữa hai đỉnh, không phải là đỉnh.

Trả về các đỉnh theo thứ tự sau:

- **Bắt đầu** từ đỉnh có $x$ nhỏ nhất; nếu có hai đỉnh như vậy, lấy đỉnh có $y$ nhỏ hơn (cao hơn trên màn hình).
- Đi vòng **[ngược chiều kim đồng hồ](concept:turn-direction) như khi nhìn ảnh trên màn hình**, với $y$ tăng dần xuống dưới: từ đỉnh bắt đầu, đi sang phải dọc theo phía dưới của hình (đi thẳng xuống trước nếu bên trái là một cạnh thẳng đứng), rồi quay về dọc theo phía trên.

![Mặt nạ của Ví dụ bên dưới và bao lồi của nó, các đỉnh được đánh số theo thứ tự cần trả về. Hai điểm rỗng nằm trên cạnh nên không có trong danh sách.](figure:hull)

Có hai trường hợp không tạo thành đa giác:

- chỉ có một điểm ảnh tiền cảnh: bao lồi là chính điểm đó;
- mọi điểm ảnh tiền cảnh nằm trên một đường thẳng, theo hướng bất kỳ: bao lồi là một đoạn thẳng, hãy trả về hai đầu của nó, bắt đầu theo quy tắc ở trên.

## Nhiệm vụ

```python
def solve(mask: np.ndarray) -> np.ndarray
```

- `mask` có kích thước `(H, W)`, dtype `bool`, $1 \le H, W \le 2048$, với ít nhất 1 và nhiều nhất 200 000 điểm ảnh tiền cảnh. Chúng không nhất thiết liền nhau.
- Trả về một mảng số nguyên kích thước `(K, 2)`, mỗi hàng $[x, y]$ là một đỉnh của bao lồi, theo thứ tự ở trên. Kết quả phải khớp chính xác.

## Ví dụ

```python
mask = np.array([[0, 1, 1, 0, 0],
                 [1, 1, 1, 1, 0],
                 [0, 1, 1, 1, 1],
                 [0, 0, 1, 0, 0]], bool)
solve(mask)
# [[0, 1],
#  [2, 3],
#  [4, 2],
#  [2, 0],
#  [1, 0]]
```

Hình ở trên vẽ chính mặt nạ này; danh sách đi qua các đỉnh từ 1 đến 5.

## Ghi chú

Thuật toán [bọc quà](concept:gift-wrapping) (gift wrapping) tốn $O(NK)$ với $N$ điểm ảnh và $K$ đỉnh: bao lồi của một hình tròn lớn có hàng trăm đỉnh, nên một vòng lặp Python qua mọi điểm ảnh sẽ quá chậm. Thuật toán [chuỗi đơn điệu của Andrew](concept:monotone-chain) (monotone chain) có chi phí chỉ nhỉnh hơn một lần sắp xếp các điểm.

- Xác định mỗi lần rẽ bằng tích có hướng (cross product) tính trên số nguyên, và so sánh nó với đúng số 0. Góc, hệ số góc và vectơ chuẩn hoá đều cần một ngưỡng sai số (tolerance), mà không ngưỡng nào đúng cả: giữa hai cạnh dài 1000 điểm ảnh, một lần rẽ thật có thể chỉ nhỏ cỡ một phần triệu radian.
- Một hình đặc có nhiều điểm ảnh hơn hẳn số mà bao lồi cần đến: trong mỗi hàng, chỉ điểm ảnh tiền cảnh ngoài cùng bên trái và ngoài cùng bên phải mới có thể là đỉnh.
- Hãy lặp trên số nguyên của Python (`.tolist()`): trong một vòng lặp Python, tính toán trên từng số của numpy (numpy scalar) chậm hơn vài lần.
- OpenCV gọi thứ tự này là `clockwise=True`, vì tài liệu của nó coi $y$ hướng lên trên.

Hình của các test mẫu cũng cho biết độ đặc: số điểm ảnh tiền cảnh ÷ số điểm ảnh có tâm nằm trong hoặc trên bao lồi.
