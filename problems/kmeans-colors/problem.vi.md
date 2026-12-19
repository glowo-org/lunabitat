---
title: K-Means Colour Quantisation
---
Một bức ảnh chụp có hàng chục nghìn màu khác nhau, nhưng thường chỉ cần vài màu là đủ để phân biệt các vùng trong ảnh. **K-means** tìm ra một bảng màu như thế, gồm $K$ màu. Tô mỗi điểm ảnh (pixel) bằng màu của nó trong bảng, thế là bạn đã **lượng tử hoá màu** (colour quantisation): ảnh GIF rút xuống còn 256 màu cũng theo cách này. Đây cũng là một cách **phân vùng ảnh** (segmentation) đơn giản, tức là chia ảnh thành các vùng.

![Mỗi điểm ảnh bên trái, chẳng hạn $x_i$, là một điểm ở hình giữa: càng sang phải càng đỏ, càng lên trên càng xanh lá (xanh dương ở đây chỗ nào cũng như nhau). Các điểm họp thành ba nhóm. K-means đặt một **tâm** (vòng tròn) vào giữa mỗi nhóm, rồi tô mỗi điểm ảnh bằng màu của tâm nhóm đó.](figure:pixels_as_points)

Vậy điểm ảnh thứ $i$ là một điểm $x_i$ có ba toạ độ: đỏ, xanh lá và xanh dương. Cả bức ảnh là một đám mây gồm $N = H \cdot W$ điểm. Bảng màu là $K$ điểm nữa, gọi là các tâm (centre) $c_0, \dots, c_{K-1}$. Đề bài cho sẵn vị trí ban đầu của chúng.

## Một lần lặp, hai bước

Hãy nhìn bốn điểm ảnh (ô vuông) và hai tâm (vòng tròn) qua hai lần lặp (iteration):

![Nét mảnh nối mỗi điểm ảnh với tâm của nó. Đường nét đứt cách đều hai tâm: mỗi điểm ảnh theo tâm nằm cùng phía với mình. Sau đó mỗi tâm đi (mũi tên) từ chỗ cũ (vòng nét đứt) đến giữa các điểm ảnh của nó. Ở lần lặp 2, $x_1$ chuyển từ $c_1$ sang $c_0$, vì $c_1$ đã đi ra xa.](figure:two_iterations)

**Gán (assign).** Mỗi điểm ảnh theo tâm gần nó nhất. **Nhãn** (label) $\ell_i$ của nó là chỉ số của tâm đó, tức là số $k$ cho khoảng cách nhỏ nhất ($\arg\min$):

$$
\ell_i = \arg\min_k \lVert x_i - c_k \rVert^2
$$

Ở đây $\lVert x_i - c_k \rVert^2$ là bình phương khoảng cách: lấy hiệu ở từng kênh đỏ, xanh lá, xanh dương, bình phương lên rồi cộng lại.

**Cập nhật (update).** Mỗi tâm chuyển đến trung bình của các điểm ảnh vừa theo nó. Gọi $S_k$ là tập các điểm ảnh có nhãn $k$ (**cụm**, hay cluster, của $c_k$) và $|S_k|$ là số điểm ảnh trong đó:

$$
c_k = \frac{1}{|S_k|} \sum_{i \in S_k} x_i
$$

## Các quy tắc để đáp án là duy nhất

- **Bằng nhau**: khi nhiều tâm cùng gần nhất, điểm ảnh theo tâm có **chỉ số $k$ nhỏ nhất**.
- **Tâm trống**: tâm không có điểm ảnh nào theo thì **đứng yên ở chỗ hiện tại**, chỗ này có thể khác chỗ ban đầu. Về sau nó vẫn có thể có điểm ảnh trở lại.
- **Số lần lặp**: chạy đúng `iters` lần lặp, mỗi lần gán một lượt rồi cập nhật một lượt.
- **Tô màu**: điểm ảnh ra thứ $i$ là tâm $c_k$ với $k = \ell_i$. Dùng nhãn của **lần gán cuối** và tâm của **lần cập nhật cuối**, không gán lại sau đó.

![Không điểm ảnh nào theo $c_2$, nên trung bình của nó là 0 chia cho 0. Bên trái: nó đứng yên. Bên phải: một cách hay dùng để tránh phép chia này là chia cho 1. Khi đó $c_2$ thành $(0, 0, 0)$, màu đen, và ở lần gán tiếp theo nó lấy mất một điểm ảnh tối của $c_0$.](figure:empty_centre)

## Nhiệm vụ

```python
def solve(image: np.ndarray, centers: np.ndarray, iters: int) -> np.ndarray
```

- `image` có kích thước `(H, W, 3)`, dtype `uint8`, $1 \le H, W \le 1024$.
- `centers` có kích thước `(K, 3)`, dtype `float64`, $1 \le K \le 256$: các tâm ban đầu. Giá trị của chúng là số nguyên trong `[0, 255]`. Chúng không nhất thiết là màu có trong ảnh, và hai tâm có thể trùng nhau.
- $1 \le$ `iters` $\le 10$, và $H \cdot W \cdot K \le 2.3 \cdot 10^7$.
- Trả về ảnh đã tô: kích thước `(H, W, 3)`, dtype `float64`, không làm tròn. Hãy tính mọi thứ bằng `float64`.

## Cách chấm

Mỗi giá trị được lệch không quá $10^{-6} \cdot \max(1, |v|)$ so với giá trị $v$ của lời giải mẫu.

Với `float64`, sai số làm tròn không bao giờ làm đổi nhãn trong các test: nếu hai khoảng cách bằng nhau thì chúng bằng nhau tuyệt đối, còn không thì tâm gần nhất thắng với cách biệt trên $10^{-4}$ (tính theo bình phương khoảng cách). Vì vậy bạn biến đổi công thức khoảng cách kiểu nào cũng ra cùng các nhãn.

## Ví dụ

```python
image = np.array([[[0, 0, 0], [20, 40, 0], [60, 120, 0], [100, 200, 0]]], np.uint8)   # 1 × 4 pixels
centers = np.array([[0, 0, 0], [20, 40, 0]], float)
solve(image, centers, 2)
# [[[10, 20, 0], [10, 20, 0], [80, 160, 0], [80, 160, 0]]]
```

Đây chính là các điểm ảnh và các tâm trong bốn hình nhỏ ở trên. Ở lần lặp 1, các nhãn là `[0, 1, 1, 1]`. Ở lần lặp 2, bình phương khoảng cách từ $x_1$ đến $c_0$ là $20^2 + 40^2 = 2000$, đến $c_1$ là $40^2 + 80^2 = 8000$, nên nó đổi sang $c_0$: các nhãn là `[0, 0, 1, 1]`, và hai tâm mới chính là các màu của ảnh ra.

Nếu `iters = 1`, đáp án sẽ là `[[[0, 0, 0], [60, 120, 0], [60, 120, 0], [60, 120, 0]]]`: $x_1$ giữ nhãn của lần gán cuối, dù lúc đó $c_0$ đã gần nó hơn.

## Ghi chú

- **Tốc độ.** Có test gán một triệu điểm ảnh mười lần, có test khoảng 90 000 điểm ảnh với 256 tâm: quá nhiều cho một vòng lặp Python qua từng điểm ảnh. Hãy tính mọi khoảng cách cùng một lúc, thành một ma trận `(N, K)`, như *IoU of Two Box Sets* làm với các cặp hộp.
- **Bộ nhớ.** Giới hạn là 1024 MB. Nếu dùng broadcasting để trừ mọi điểm ảnh cho mọi tâm, bạn tạo ra một mảng `(N, K, 3)` có thể tới 526 MB, và bình phương của nó tốn thêm chừng ấy nữa. Một mảng `(N, K)` chỉ tốn tối đa 175 MB.
- **Bỏ trục thứ ba.** Khai triển bình phương: $\lVert x - c \rVert^2 = \lVert x \rVert^2 - 2\, x \cdot c + \lVert c \rVert^2$. Số hạng ở giữa, tính cho mọi cặp cùng một lúc, là một phép nhân ma trận. Hãy xem mỗi số hạng còn lại phụ thuộc vào cái gì. Nhớ giữ `float64`: các số hạng lớn gần như triệt tiêu nhau, và `float32` làm mất những chữ số quyết định nhãn.
- **Cách khác.** Giới hạn thời gian gấp 30 lần thời gian của lời giải mẫu. Vì vậy chia các điểm ảnh thành từng khối, hoặc xét lần lượt từng tâm và giữ lại khoảng cách nhỏ nhất đến lúc đó, cũng có thể qua.
- **Vì sao nó dừng lại.** Hãy cộng bình phương sai số khi tô mỗi điểm ảnh bằng tâm của nó. Mỗi bước chỉ có thể làm tổng này giảm hoặc giữ nguyên. Vì vậy đến một lúc nào đó các nhãn thôi thay đổi, và từ đó không còn gì di chuyển: bạn có thể dừng sớm ở đấy. Nó dừng ở đâu còn tuỳ các tâm ban đầu, nên các thư viện chọn chúng cẩn thận (k-means++) và chạy thử nhiều lần.
