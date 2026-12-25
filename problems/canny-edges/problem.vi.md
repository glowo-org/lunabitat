Chỉ lấy ngưỡng (threshold) [độ lớn Sobel](concept:image-gradients) thì được những cạnh (edge) rất xấu. Một ranh giới mờ hiện lên thành cả một dải dày vài điểm ảnh, và không có ngưỡng nào là vừa: ngưỡng thấp để lọt nhiễu, ngưỡng cao cắt đứt cạnh ở mọi chỗ độ tương phản giảm xuống. Bộ phát hiện cạnh **Canny** sửa cả hai lỗi bằng hai ý tưởng. **Non-maximum suppression** (loại các điểm không phải cực đại) làm mảnh (thinning) mỗi dải, chỉ giữ lại đường đỉnh của nó. **Hysteresis** dùng hai ngưỡng, nhờ đó một đoạn cạnh mờ vẫn được giữ nếu nó nối với một đoạn rõ.

**1. Gradient.** Tính $g_x$ và $g_y$ đúng như trong *Sobel Gradient Magnitude*: tương quan chéo (cross-correlation), replicate padding, kernel có các hàng $(-1, 0, 1)$, $(-2, 0, 2)$, $(-1, 0, 1)$ cho $g_x$ và chuyển vị (transpose) của nó cho $g_y$. Độ lớn (magnitude) là $M = \sqrt{g_x^2 + g_y^2}$. $x$ là cột, $y$ là hàng.

**2. Non-maximum suppression.** Một điểm ảnh chỉ được giữ lại nếu $M$ tại đó là cực đại dọc theo hướng gradient, tức là theo hướng cắt ngang cạnh. Hướng này là góc $\theta = \operatorname{atan2}(g_y, g_x)$ lấy modulo 180° (hai gradient ngược chiều cắt ngang cạnh theo cùng một đường thẳng), làm tròn về góc gần nhất trong 0°, 45°, 90°, 135°: đó là **cung (sector)** của điểm ảnh. Vì $y$ hướng xuống, 45° là hướng sang phải và **xuống dưới**. Mỗi cung ứng với hai điểm ảnh kề của điểm ảnh $(y, x)$, điểm thứ nhất (first) và điểm thứ hai (second):

```
θ                                cung     điểm thứ nhất     điểm thứ hai
[0°, 22.5°) hoặc [157.5°, 180°)    0°     (y,   x-1)        (y,   x+1)
[22.5°, 67.5°)                    45°     (y-1, x-1)        (y+1, x+1)
[67.5°, 112.5°)                   90°     (y-1, x)          (y+1, x)
[112.5°, 157.5°)                 135°     (y-1, x+1)        (y+1, x-1)
```

Điểm ảnh được giữ lại khi $M > M(\text{first})$ và $M \ge M(\text{second})$. Một phép so sánh là lớn hơn hẳn, phép kia cho phép bằng: nhờ vậy, khi hai điểm ảnh ở hai bên một cạnh có $M$ bằng nhau thì còn lại đúng một điểm ảnh, là điểm gặp trước khi duyệt ảnh từng hàng từ trên xuống, trong mỗi hàng từ trái sang phải (raster order), chứ không phải cả hai hay không điểm nào. Điểm ảnh kề nằm ngoài ảnh có độ lớn 0. Điểm ảnh có $M = 0$ thì không có hướng và không bao giờ được giữ lại.

**3. Hysteresis.** Cho hai ngưỡng $\texttt{low} \le \texttt{high}$. Trong các điểm ảnh còn lại sau bước 2, một điểm là **mạnh (strong)** nếu $M \ge \texttt{high}$, và là **yếu (weak)** nếu $\texttt{low} \le M < \texttt{high}$; điểm nào dưới `low` thì bị bỏ. Bản đồ cạnh (edge map) gồm mọi điểm mạnh, cùng mọi điểm yếu nối được với một điểm mạnh qua một chuỗi điểm yếu, mỗi bước của chuỗi đi sang một trong 8 điểm ảnh kề. Nói cách khác: gộp chung các điểm yếu và điểm mạnh, xét các [thành phần liên thông theo 8 hướng (8-connected components)](concept:connected-components) mà chúng tạo thành, rồi giữ lại những thành phần có ít nhất một điểm mạnh.

![Ví dụ bên dưới. Xanh dương: $M \ge \texttt{high}$; cam: từ $\texttt{low}$ đến dưới $\texttt{high}$. Các điểm bị gạch chéo có cùng $M$ với những điểm màu cam được giữ, nhưng không có chuỗi nào nối chúng với một điểm màu xanh.](figure:three_steps)

Bộ phát hiện cạnh Canny trong thực tế làm mờ ảnh bằng bộ lọc Gauss (Gaussian) trước tiên, vì nhiễu cảm biến khiến điểm ảnh nào cũng có một gradient nhỏ ngẫu nhiên, và nếu chỉ làm mảnh thì cạnh giả sẽ còn lại khắp nơi. Trong bài này, bạn bắt đầu thẳng từ ảnh được cho.

## Nhiệm vụ

```python
def solve(image: np.ndarray, low: int, high: int) -> np.ndarray
```

- `image` có kích thước `(H, W)`, dtype `uint8`, $1 \le H, W \le 1024$. Hãy đổi kiểu trước khi trừ: phép tính trên `uint8` bị tràn số và quay vòng (wrap around).
- `low` và `high` là số nguyên, $1 \le \texttt{low} \le \texttt{high} \le 1000$.
- Trả về bản đồ cạnh kiểu boolean, kích thước `(H, W)`. Kết quả phải khớp chính xác.

## Ví dụ

```python
image = np.zeros((5, 9), np.uint8)
image[2:, :4] = 10     # a faint step below row 1, in the left part
image[:, 4:] = 200     # a clear step between columns 3 and 4
image[:, 7:] = 210     # a faint step between columns 6 and 7
solve(image, 30, 150).astype(int)
# [[0, 0, 0, 1, 0, 0, 0, 0, 0],
#  [1, 1, 1, 1, 0, 0, 0, 0, 0],
#  [0, 0, 0, 1, 0, 0, 0, 0, 0],
#  [0, 0, 0, 1, 0, 0, 0, 0, 0],
#  [0, 0, 0, 1, 0, 0, 0, 0, 0]]
```

- Bậc sáng rõ cho $M$ từ 760 đến 800 ở cột 3 và cột 4. Ở hàng nào cột 3 cũng lớn hơn, hoặc bằng và được giữ vì đứng trước.
- Bậc mờ nằm ngang cho $M = 40$ ở hàng 1 và hàng 2; hai hàng bằng nhau nên hàng 1 được giữ. Ba điểm yếu của nó được giữ đến cuối: chuỗi `(1, 0)`, `(1, 1)`, `(1, 2)` kết thúc ở điểm kề với điểm mạnh `(1, 3)`.
- Bậc mờ thẳng đứng cũng cho $M = 40$, và cột 6 còn lại sau khi làm mảnh. Nó không chạm vào điểm mạnh nào nên bị bỏ.

## Ghi chú

- Ở đây $g_x$ và $g_y$ là số nguyên, nên $M^2 = g_x^2 + g_y^2$ là chính xác: hãy so sánh các bình phương, kể cả với $\texttt{low}^2$ và $\texttt{high}^2$. Với hai điểm ảnh có cùng $M^2$, `np.hypot` có thể cho hai kết quả lệch nhau ở bit cuối, và chừng đó đủ làm sai một trường hợp bằng nhau. Ranh giới giữa các cung thì không đáng lo: $\tan 22.5^\circ$ là số vô tỉ, nên không gradient nguyên nào nằm đúng trên ranh giới.
- Làm mảnh không cần vòng lặp qua từng điểm ảnh: hãy so sánh $M$ với các bản sao đã dịch đi của chính nó.
- Một cạnh mờ có thể kéo dài hàng nghìn điểm ảnh tính từ đoạn mạnh duy nhất của nó, và đi lên cũng dễ như đi xuống. Duyệt ảnh một lượt thì không theo hết được nó, còn mỗi bước của chuỗi lại duyệt cả ảnh một lượt thì quá chậm. [Tìm kiếm theo chiều rộng (breadth-first search)](concept:breadth-first-search) từ các điểm mạnh chỉ đi qua các điểm ảnh cạnh.
