---
title: Convex Hull of a Shape
---
Căng một sợi dây thun quanh một hình rồi thả tay: sợi dây co lại, ôm lấy hình và tạo thành **bao lồi** (convex hull) của nó.

![Xám: các điểm ảnh (pixel) của hai hình, gọi là **tiền cảnh** (foreground); mỗi chấm là tâm của một điểm ảnh. Xanh lá: sợi dây thun ôm quanh các tâm. **Độ đặc** (solidity): số điểm ảnh tiền cảnh ÷ số điểm ảnh có tâm nằm trong vòng dây hoặc ngay trên dây.](figure:rubber_band)

Giữa bàn tay và bao lồi của nó có những khoảng trống (convexity defects). Các chương trình cổ điển dựa vào chúng để đếm số ngón tay đang xoè. Độ đặc gói các khoảng trống đó vào một con số; các test mẫu cũng ghi số này.

## Cần trả về gì

Mỗi điểm ảnh tiền cảnh được tính là một **điểm** $(x, y)$ đặt tại tâm của nó: $x$ là cột, $y$ là hàng. Bao lồi là đa giác lồi (không có chỗ lõm) nhỏ nhất chứa tất cả các điểm đó. Hãy trả về các góc của nó, gọi là các **đỉnh** (vertex).

![Mặt nạ (mask) của phần Ví dụ. Xanh lá: bao lồi và chiều đi quanh nó. Chấm trắng: ở đó đường đi không rẽ, nên không phải là đỉnh.](figure:walk_round)

- **Chỉ lấy đỉnh.** Bỏ mọi điểm nằm trên cạnh nối hai đỉnh.
- **Bắt đầu** từ đỉnh có $x$ nhỏ nhất. Nếu có nhiều đỉnh như vậy, lấy đỉnh có $y$ nhỏ nhất trong số đó.
- **Chiều đi: ngược chiều kim đồng hồ như bạn nhìn thấy trên màn hình**, với $y$ hướng xuống. Từ điểm bắt đầu, đi sang phải dọc theo phía dưới của hình (nếu bên trái là một cạnh thẳng đứng thì đi thẳng xuống trước), rồi vòng về theo phía trên.
- **Chỉ có một điểm ảnh tiền cảnh:** trả về chính điểm đó.
- **Mọi điểm ảnh tiền cảnh nằm trên một đường thẳng**, theo hướng bất kỳ: trả về hai đầu của đoạn thẳng, điểm bắt đầu chọn như trên.

## Rẽ về phía nào?

Đi từ $a$ đến $b$ rồi đến $c$, và tính tích có hướng (cross product) của hai bước đi:

$$
d = (b_x - a_x) \cdot (c_y - b_y) - (b_y - a_y) \cdot (c_x - b_x)
$$

![Ba đường đi qua các điểm ảnh của phần Ví dụ, $y$ hướng xuống. Dấu của $d$ cho biết bạn rẽ về phía nào tại $b$. Nét đứt: hướng đi nếu cứ đi thẳng.](figure:three_turns)

Khi bao lồi là một đa giác, ba đỉnh liên tiếp nào cũng cho $d < 0$ (sau đỉnh cuối là đỉnh đầu). Sách giáo khoa vẽ $y$ hướng lên, và ở đó rẽ ngược chiều kim đồng hồ thì $d > 0$; trên màn hình, dấu bị đảo lại. *Normals, Areas and Lines Through Points* giải thích vì sao.

## Nhiệm vụ

```python
def solve(mask: np.ndarray) -> np.ndarray
```

- `mask` có kích thước `(H, W)`, dtype `bool`, $1 \le H, W \le 2048$, có ít nhất 1 và nhiều nhất 200 000 điểm ảnh tiền cảnh (`True`). Chúng không nhất thiết phải liền nhau.
- Trả về một mảng số nguyên kích thước `(K, 2)`, mỗi hàng $[x, y]$ là một đỉnh của bao lồi, theo thứ tự nêu trên. Kết quả phải khớp chính xác.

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

Đường đầu tiên trong ba đường đi ở trên xuất phát từ `(0, 1)`, rẽ tại `(2, 3)` rồi đi tiếp đến `(4, 2)`:

$$
d = (2 - 0) \cdot (2 - 3) - (3 - 1) \cdot (4 - 2) = -2 - 4 = -6
$$

## Ghi chú

Thuật toán bọc quà (gift wrapping) phải quét cả $N$ điểm ảnh để tìm ra mỗi đỉnh trong $K$ đỉnh: $O(N \cdot K)$. Một hình đĩa lớn có thể có hàng trăm đỉnh, quá nhiều lượt quét cho một vòng lặp Python.

**Thuật toán chuỗi đơn điệu của Andrew** (Andrew's monotone chain) chỉ cần sắp xếp một lần, theo $x$ rồi theo $y$, và quét hai lượt: từ trái sang phải cho phía dưới, từ phải sang trái cho phía trên. Mỗi lượt giữ một ngăn xếp (stack) chứa đường viền tìm được đến lúc đó. Chừng nào hai điểm cuối của ngăn xếp và điểm mới chưa tạo thành một lần rẽ ngược chiều kim đồng hồ, hãy bỏ điểm cuối ra.

![Một thời điểm của lượt quét đầu, $y$ hướng xuống. Bỏ điểm cuối xong, đường đi rẽ ngược chiều kim đồng hồ, nên điểm mới được thêm vào.](figure:one_pop)

- Chỉ dùng số nguyên, và so sánh $d$ với đúng số 0. Góc, hệ số góc và vectơ đã chuẩn hoá đều cần một ngưỡng sai số (tolerance), mà không ngưỡng nào đúng cho mọi trường hợp: giữa hai cạnh dài 1000 điểm ảnh, một góc rẽ có thật có thể chỉ nhỏ cỡ một phần triệu radian.
- Trong mỗi hàng, chỉ điểm ảnh tiền cảnh ngoài cùng bên trái và ngoài cùng bên phải mới có thể là đỉnh.
- Hãy quét trên số nguyên của Python (`.tolist()`): trong một vòng lặp Python, số vô hướng của numpy (numpy scalar) chậm hơn từ hai đến năm lần.
- OpenCV gọi thứ tự này là `clockwise=True`, vì tài liệu của nó coi $y$ hướng lên.
