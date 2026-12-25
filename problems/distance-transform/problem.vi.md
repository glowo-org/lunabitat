**Phép biến đổi khoảng cách (distance transform)** cho biết mỗi điểm ảnh của một mặt nạ (mask) nhị phân cách nền (background) bao xa. Chỉ cần so kết quả với một ngưỡng (threshold) là thực hiện được phép co (erosion) với một đĩa tròn có bán kính tuỳ ý. Các đỉnh của nó nằm gần tâm của những vật chạm nhau, và thuật toán watershed bắt đầu từ đó để tách chúng ra. So từng điểm ảnh với mọi điểm ảnh nền thì quá chậm, nhưng bình phương khoảng cách là tổng của hai bình phương, nên việc tìm kiếm trong hai chiều tách được thành hai lượt, mỗi lượt chỉ trong một chiều.

`mask` là `True` ở tiền cảnh (foreground) và `False` ở nền. Với mỗi điểm ảnh (hàng $y$, cột $x$), hãy tính **bình phương khoảng cách Euclid** đến điểm ảnh nền gần nhất:

$$
D[y, x] = \min_{\text{điểm ảnh nền } (y', x')} \left[ (y - y')^2 + (x - x')^2 \right]
$$

Với một điểm ảnh nền, điểm ảnh nền gần nhất là chính nó, nên ở đó $D$ bằng 0. Bình phương khoảng cách là số nguyên, nên đáp án là con số chính xác: không cần căn bậc hai, không phải làm tròn. Mặt nạ nào cũng có ít nhất một điểm ảnh nền, nhưng một hàng hay một cột riêng lẻ thì có thể không có điểm nào.

**Vì sao hai lượt là đủ.** Mọi điểm ảnh nền trên cùng một hàng $y'$ có chung số hạng $(y - y')^2$, nên điểm tốt nhất trong số đó chính là điểm gần nhất theo $x$. Gọi $G[y', x]$ là khoảng cách từ cột $x$ đến điểm ảnh nền gần nhất **của hàng $y'$**, bằng vô cực nếu hàng đó không có điểm ảnh nền. Khi đó

$$
D[y, x] = \min_{\text{hàng } y'} \left[ (y - y')^2 + G[y', x]^2 \right]
$$

![Ví dụ bên dưới, nền màu xám. Với điểm ảnh $(1, 1)$, mỗi hàng đưa ra điểm ảnh nền gần nhất của mình: $y - y'$ màu cam, $G$ màu xanh dương. Hàng 1 không có điểm nào, và hàng 2 thắng: đáp án ở đó là 2.](figure:rows_compete)

Lượt thứ nhất đi dọc theo từng hàng và cho ra $G$; lượt thứ hai đi dọc theo từng cột, và chỉ đọc đúng cột đó của $G$. Lượt thứ hai không phải là lặp lại lượt thứ nhất: thứ cộng được với nhau là các bình phương, không phải các khoảng cách.

## Nhiệm vụ

```python
def solve(mask: np.ndarray) -> np.ndarray
```

- `mask` có kích thước `(H, W)`, dtype `bool`, $1 \le H, W \le 2048$, và có ít nhất một điểm ảnh nền (`False`).
- Trả về mảng số nguyên $D$ kích thước `(H, W)`. Mọi giá trị phải khớp chính xác.

## Ví dụ

```python
mask = np.array([[1, 1, 1, 0],
                 [1, 1, 1, 1],
                 [0, 1, 1, 1]], bool)
solve(mask)
# [[4, 4, 1, 0],
#  [1, 2, 2, 1],
#  [0, 1, 4, 4]]
```

Hàng của chính điểm ảnh cũng có thể thắng: $D[0, 1] = 4$ đến từ hàng 0 ($G[0, 1] = 2$), nhỏ hơn giá trị của hàng 2 ($2^2 + 1^2 = 5$).

## Ghi chú

- Ở lượt thứ hai, nếu với mỗi $y$ lại thử mọi $y'$ thì mỗi điểm ảnh tốn $O(H)$, tức khoảng $8.6 \cdot 10^9$ bước ở test lớn nhất. Ngay cả khi viết thành một vòng lặp numpy theo độ lệch $y - y'$, cách này vẫn ở sát giới hạn thời gian: máy chấm này có thể cho qua, máy khác thì không.
- Trong một cột, mỗi hàng cho một parabol theo $y$, và $D$ là [đường bao dưới (lower envelope) của các parabol đó](concept:lower-envelope-of-parabolas). Có thể tìm nó trong $O(H)$ cho cả cột (Felzenszwalb và Huttenlocher).
- Để làm việc đó, một vòng lặp Python dọc theo từng cột là đủ nhanh nếu dùng list của Python, như trong *Connected Components*; truy cập từng phần tử của mảng numpy chậm hơn vài lần.
- Các cách đơn giản hơn không cho kết quả chính xác. Khoảng cách city-block và khoảng cách chamfer chỉ xấp xỉ khoảng cách Euclid, còn cách truyền điểm ảnh nền gần nhất từ điểm ảnh này sang điểm ảnh kề thì sai ở một vài điểm ảnh.
