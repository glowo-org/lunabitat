Căng một sợi dây thun quanh một hình rồi buông tay. Sợi dây co lại, và đường viền mà nó tạo thành là **bao lồi** (convex hull) của hình đó.

![Một bàn tay xoè ghép từ các pixel (xám) và bao lồi của nó (xanh lá). Sợi dây chạm vào các đầu ngón tay và đi thẳng qua khe hở giữa các ngón.](figure:rubber_band)

Hãy nhìn những chỗ sợi dây bao quanh mà để trống. **Độ đặc** (solidity), bằng diện tích hình ÷ diện tích bao lồi, đo điều này: gần 1 với hình tròn hay hình vuông, thấp hơn nhiều với ngôi sao. Bàn tay ở trên lấp 64 trong số 79 pixel có tâm nằm trong bao lồi của nó, nên độ đặc khoảng 0.81. Các khe hở đó được gọi là **khuyết lồi** (convexity defects), và các chương trình từ trước thời học sâu dựa vào chúng để đếm số ngón tay giơ lên.

**Các điểm.** Mỗi pixel tiền cảnh (foreground) được tính là một điểm $(x, y)$, chính là tâm của nó: $x$ là cột, đếm sang phải, còn $y$ là hàng, đếm xuống dưới. Bao lồi là đa giác lồi nhỏ nhất chứa tất cả các điểm này. Để ý trong hình: sợi dây đi qua tâm của các pixel ngoài cùng, chứ không vòng quanh góc của chúng.

**Các đỉnh.** Bạn chỉ trả về các **đỉnh** (vertices) của bao lồi: những điểm mà tại đó đường viền thật sự đổi hướng. Một điểm nằm trên cạnh của bao lồi, ở giữa hai đỉnh, không phải là đỉnh.

![Các đỉnh, đánh số theo thứ tự bạn trả về. Đường đi bắt đầu ở điểm tím và theo các mũi tên. Các điểm rỗng nằm trên một cạnh, nên không có trong danh sách.](figure:walk)

**Thứ tự.** Danh sách của bạn là một vòng đi quanh bao lồi.

- **Bắt đầu** ở đỉnh có $x$ nhỏ nhất. Nếu nhiều đỉnh có cùng $x$ đó, lấy đỉnh có $y$ nhỏ nhất trong số chúng, tức là đỉnh cao nhất trên màn hình. Trong hình, đỉnh 1 và đỉnh 2 cùng ở cột 0, và đường đi bắt đầu ở đỉnh phía trên.
- Đi vòng **ngược chiều kim đồng hồ như ta nhìn thấy trên màn hình**, nơi $y$ tăng dần xuống dưới. Vậy đường đi trước hết đi xuống và sang phải, dọc theo phía dưới của hình (đi thẳng xuống trước nếu bên trái là một cạnh thẳng đứng). Rồi nó quay về dọc theo phía trên.

**Dấu của một lần rẽ.** Nếu bạn tự mình đi trên đường này, bạn rẽ trái ở mọi đỉnh. Có một công thức kiểm tra được điều đó. Đi từ $a$ tới $b$, rồi từ $b$ tới $c$, và tính

$$
d = (b_x - a_x) \cdot (c_y - b_y) - (b_y - a_y) \cdot (c_x - b_x)
$$

Đây là tích có hướng 2D (2D cross product) của hai bước đi. Trên màn hình, $d$ âm khi rẽ trái, dương khi rẽ phải, và bằng 0 khi đi thẳng.

![Ba đường đi trên màn hình, $y$ hướng xuống. Xanh dương: từ $a$ tới $b$. Cam: từ $b$ tới $c$.](figure:turns)

Thử với đường bên trái: bước đầu là $(3, 1)$ và bước sau là $(2, -2)$, nên $d = 3 \cdot (-2) - 1 \cdot 2 = -8$. Vậy khi bao lồi là một đa giác, mọi bộ ba đỉnh liên tiếp $a, b, c$ trong danh sách của bạn (sau đỉnh cuối là đỉnh đầu) phải cho $d < 0$.

**Không có đa giác.** Có hai trường hợp không có gì để đi vòng quanh:

- chỉ có một pixel tiền cảnh: bao lồi là chính điểm đó;
- mọi pixel tiền cảnh nằm trên một đường thẳng, theo hướng bất kỳ: bao lồi là một đoạn thẳng. Trả về hai đầu của nó, với cùng quy tắc về điểm bắt đầu.

![Một pixel, một đường xiên và một đường thẳng đứng, kèm danh sách cần trả về. Điểm tím đứng đầu danh sách.](figure:no_polygon)

## Nhiệm vụ

```python
def solve(mask: np.ndarray) -> np.ndarray
```

- `mask` có kích thước `(H, W)`, dtype `bool`, $1 \le H, W \le 2048$, với ít nhất 1 và nhiều nhất 200 000 pixel tiền cảnh. Chúng không nhất thiết liền nhau.
- Trả về một mảng số nguyên kích thước `(K, 2)`, mỗi đỉnh của bao lồi là một hàng $[x, y]$, theo thứ tự ở trên. Kết quả phải khớp chính xác.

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

![Mask của ví dụ và bao lồi của nó. Số cột ở phía trên, số hàng ở bên trái.](figure:example)

Pixel ngoài cùng bên trái là $(0, 1)$, nên đường đi bắt đầu ở đó. Nó đi xuống $(2, 3)$ ở dưới cùng, đi lên $(4, 2)$ ở bên phải, rồi quay về dọc theo phía trên qua $(2, 0)$ và $(1, 0)$. Các pixel $(1, 2)$ và $(3, 1)$ cũng nằm trên đường viền, nhưng ở giữa một cạnh, nên bị loại khỏi danh sách.

## Ghi chú

Cách trực tiếp, **gói quà** (gift wrapping), đứng ở một đỉnh và xét mọi pixel để tìm đỉnh kế tiếp. Với $N$ pixel và $K$ đỉnh, cách này tốn $O(NK)$. Bao lồi của một hình tròn lớn có hàng trăm đỉnh, nên dùng vòng lặp Python qua mọi pixel thì quá chậm.

**Chuỗi đơn điệu của Andrew** (Andrew's monotone chain) chỉ cần sắp xếp một lần. Xếp các điểm theo $x$, rồi theo $y$. Quét qua chúng một lần từ trái sang phải để có phần dưới của bao lồi, và một lần từ phải sang trái để có phần trên. Giữ đường viền tìm được đến lúc này trong một ngăn xếp (stack). Trước khi thêm một điểm, hãy xem nó tạo ra lần rẽ nào với hai điểm cuối của ngăn xếp. Nếu đó không phải là rẽ trái, điểm cuối không thể là đỉnh: bỏ nó đi, rồi xem lại.

![Một bước của lượt quét dọc phía dưới. Điểm mới $c$ tạo ra một lần rẽ phải tại $b$, nên $b$ (đỏ) nằm bên trong bao lồi và bị bỏ. Các điểm xám đã bị bỏ từ trước.](figure:one_step)

- Giữ $d$ là số nguyên và so sánh nó với đúng số 0. Góc, hệ số góc và vectơ chuẩn hoá đều cần một ngưỡng sai số (tolerance), mà không ngưỡng nào đúng cả: giữa hai cạnh dài 1000 pixel, một lần rẽ thật có thể chỉ nhỏ cỡ một phần triệu radian.
- Một hình đặc có nhiều pixel hơn hẳn số mà bao lồi của nó dùng đến. Trong mỗi hàng, chỉ pixel tiền cảnh ngoài cùng bên trái và ngoài cùng bên phải mới có thể là đỉnh.
- Chạy lượt quét trên số nguyên của Python (`.tolist()`). Tính toán trên từng số của numpy (numpy scalar) trong một vòng lặp Python chậm hơn vài lần.
- Sách giáo khoa và tài liệu của OpenCV vẽ $y$ hướng lên, và ở đó rẽ trái cho số dương. Vì thế OpenCV gọi thứ tự này là `clockwise=True`.

Hình của các test mẫu cũng cho biết độ đặc, tính bằng pixel: số pixel tiền cảnh ÷ số pixel có tâm nằm trong bao lồi.
