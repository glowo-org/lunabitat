Hãy nhìn bức ảnh nhỏ bên dưới, ở bên trái. 108 pixel của nó có hơn 100 màu khác nhau, vậy mà bạn sẽ tả nó chỉ bằng ba màu: đỏ cà chua, xanh lá cây, nâu đất. **K-means** tự tìm ra một danh sách ngắn như thế, gọi là **bảng màu** (palette). Nó tìm $K$ màu, mỗi màu là trung bình của những pixel gần nó hơn các màu còn lại.

![Trái: một bức ảnh. Giữa: mỗi pixel của ảnh là một chấm nhỏ, đặt theo giá trị đỏ $R$ và giá trị xanh lục $G$ của nó (mọi pixel có cùng giá trị xanh lam). Chúng tụ thành ba nhóm, và các chấm lớn có viền $c_0, c_1, c_2$ là các tâm mà k-means tìm được, mỗi nhóm một tâm. Phải: mỗi pixel được tô bằng màu của tâm của nó.](figure:palette)

Tô mỗi pixel bằng màu của nó trong bảng màu gọi là **lượng tử hoá màu** (colour quantisation): ảnh GIF rút xuống còn 256 màu bằng cách này. Đây cũng là một phép phân vùng ảnh (segmentation) đơn giản, vì nó cho biết những pixel nào thuộc về nhau. *Otsu's Threshold* cắt histogram của các mức xám làm hai; k-means cắt một đám mây màu thành $K$ phần.

**Pixel là điểm.** Một pixel có ba số R, G và B, nên nó là một điểm $x_i$ trong không gian có ba trục. Bức ảnh cho $N = H \cdot W$ điểm như vậy. Bảng màu là $K$ điểm nữa, gọi là các **tâm** (centre) $c_0, \dots, c_{K-1}$. Bạn được cho sẵn vị trí ban đầu của chúng. Sau đó bạn lặp lại hai bước: **gán** (assign: mỗi pixel vào nhóm của tâm gần nhất) và **cập nhật** (update: mỗi tâm dời tới trung bình các pixel của nó). Làm cả hai bước một lần là một **vòng lặp** (iteration) của thuật toán Lloyd.

![Một vòng lặp trên chính các pixel đó, với các tâm ban đầu chọn dở: hai tâm ở pixel lá, một tâm ở pixel đất, không tâm nào ở quả cà chua. Trái: mỗi pixel được nối với tâm gần nhất bằng một đoạn thẳng mang màu của tâm. Giữa: mỗi tâm dời từ chỗ cũ (chấm nhỏ rỗng) tới trung bình các pixel của nó. Phải: bước gán tiếp theo. Tâm $c_0$ đã dời về phía các pixel cà chua, và giờ nó giành được gần hết số pixel đó.](figure:two_steps)

**Bước 1, gán.** Mỗi pixel vào nhóm của tâm gần nhất. Gần nhất nghĩa là bình phương khoảng cách Euclid, cộng trên cả ba kênh màu, là nhỏ nhất. Chỉ số của tâm đó là **nhãn** (label) $\ell_i$ của pixel, và các pixel cùng nhãn tạo thành một **cụm** (cluster):

$$\ell_i = \arg\min_k \lVert x_i - c_k \rVert^2$$

Nếu có nhiều tâm gần bằng nhau, pixel chọn tâm có **chỉ số $k$ nhỏ nhất**. Ví dụ, $(30, 0, 0)$ có bình phương khoảng cách bằng 100 tới cả $c_0 = (20, 0, 0)$ lẫn $c_1 = (40, 0, 0)$, nên nó chọn $c_0$.

**Bước 2, cập nhật.** Mỗi tâm dời tới màu trung bình của những pixel vừa chọn nó. Gọi $S_k$ là tập các pixel có nhãn $k$:

$$c_k = \frac{1}{|S_k|} \sum_{i \in S_k} x_i$$

**Tâm không có pixel thì đứng yên.** Nếu không pixel nào chọn $c_k$ thì không có gì để lấy trung bình. Hãy giữ tâm ở vị trí hiện tại của nó, vị trí này không nhất thiết là vị trí ban đầu. Đừng bỏ nó đi và cũng đừng dời nó: nó có thể giành được pixel ở một vòng lặp sau.

![Năm pixel và hai tâm. Trái: cả năm pixel chọn $c_0$, và $c_0$ dời tới trung bình của chúng. Không pixel nào chọn $c_1$, nên nó đứng yên. Phải: giờ $c_0$ ở xa pixel trên cùng, và $c_1$ giành được pixel đó.](figure:empty_centre)

**Dừng và tô màu.** Chạy đúng `iters` vòng lặp. Sau đó tô mỗi pixel bằng màu $c_k$ ứng với nhãn $k = \ell_i$ của nó, dùng nhãn của bước gán cuối cùng và tâm của bước cập nhật cuối cùng. Như vậy mỗi pixel nhận màu trung bình của cụm mà nó thuộc về khi dừng. Đừng gán thêm lần nữa sau lần cập nhật cuối.

**Vì sao hai bước này hiệu quả.** Tô pixel $i$ bằng màu của tâm thì có sai số. Cộng bình phương sai số của mọi pixel:

$$J = \sum_i \lVert x_i - c_k \rVert^2 \quad \text{với } k = \ell_i$$

Không bước nào làm $J$ lớn lên. Khi các tâm cố định, tâm gần nhất là nhãn tốt nhất cho một pixel. Khi các nhãn cố định, trung bình là điểm có tổng bình phương khoảng cách tới các pixel của nó nhỏ nhất. Chỉ có hữu hạn cách gán nhãn cho các pixel, nên đến một vòng lặp nào đó các nhãn thôi thay đổi, và từ đó trở đi không còn gì di chuyển. Nếu dừng sớm ở thời điểm ấy, bạn được đúng kết quả như khi chạy đủ `iters` vòng lặp.

## Nhiệm vụ

```python
def solve(image: np.ndarray, centers: np.ndarray, iters: int) -> np.ndarray
```

- `image` có kích thước `(H, W, 3)`, kiểu `uint8`, $1 \le H, W \le 1024$.
- `centers` có kích thước `(K, 3)`, kiểu `float64`, $1 \le K \le 256$: các tâm ban đầu. Giá trị của chúng là số nguyên trong `[0, 255]`. Chúng thường là màu có trong ảnh, nhưng không bắt buộc, và có thể có hai tâm bằng nhau.
- $1 \le$ `iters` $\le 10$, và $H \cdot W \cdot K \le 2.3 \cdot 10^7$.
- Trả về ảnh đã tô: kích thước `(H, W, 3)`, kiểu `float64`, không làm tròn. Hãy làm mọi phép tính bằng `float64`.

## Cách chấm

Mỗi giá trị phải lệch không quá $10^{-6} \cdot \max(1, |v|)$ so với giá trị $v$ của lời giải mẫu.

Trong các test, sai số làm tròn không bao giờ quyết định một nhãn, nên công thức ở trên và mọi cách biến đổi của nó đều cho cùng các nhãn khi tính bằng `float64`:

- Khi có nhiều tâm cách một pixel đúng bằng nhau, toạ độ của các tâm đó là số nguyên, và `float64` tính những khoảng cách như vậy chính xác tuyệt đối. Đó là bằng nhau thật, và chỉ số nhỏ nhất thắng.
- Trong mọi trường hợp khác, tâm gần nhất hơn tâm gần thứ hai trên $10^{-4}$ về bình phương khoảng cách, còn sai số làm tròn ở đây luôn dưới $10^{-9}$.

## Ví dụ

```python
image = np.array([[[0, 0, 0], [20, 40, 0], [60, 120, 0], [100, 200, 0]]], np.uint8)   # 1 × 4 pixels
centers = np.array([[0, 0, 0], [20, 40, 0]], float)
solve(image, centers, 2)
# [[[10, 20, 0], [10, 20, 0], [80, 160, 0], [80, 160, 0]]]
```

![Bốn màu nằm trên cùng một đường thẳng của không gian RGB, nên chiều từ trái sang phải trên hình là vị trí dọc theo đường thẳng đó: hãy so sánh khoảng cách theo chiều ngang. Đọc mỗi vòng lặp từ trên xuống: pixel chọn tâm, rồi tâm dời đi. Các ô vuông cho thấy các pixel được tô màu gì nếu bạn dừng sau vòng lặp này.](figure:example_steps)

**Vòng lặp 1.** Chỉ pixel 0 gần tâm 0 nhất, nên các nhãn là `[0, 1, 1, 1]`. Các tâm dời tới `(0, 0, 0)` và `(60, 120, 0)`.

**Vòng lặp 2.** Pixel 1, `(20, 40, 0)`, giờ có bình phương khoảng cách `20² + 40² = 2000` tới tâm 0 và `40² + 80² = 8000` tới tâm 1, nên nó đổi sang tâm 0. Các nhãn là `[0, 0, 1, 1]`, và các tâm dời tới `(10, 20, 0)` và `(80, 160, 0)`, chính là các màu của kết quả.

Với `iters = 1`, đáp án sẽ là `[[[0, 0, 0], [60, 120, 0], [60, 120, 0], [60, 120, 0]]]`. Hãy nhìn pixel 1 ở đó: sau khi cập nhật, tâm 0 gần nó hơn, nhưng nó vẫn giữ nhãn của bước gán cuối cùng.

## Ghi chú

- **Tốc độ.** Vòng lặp Python chạy qua từng pixel thì quá chậm: test lớn nhất có một triệu pixel, gán mười lần, và có test khoảng 90 000 pixel với 256 tâm. Hãy tính khoảng cách từ mọi pixel tới mọi tâm cùng một lúc, thành một ma trận `(N, K)`. *IoU of Two Box Sets* làm đúng như vậy với các hộp.
- **Bộ nhớ.** Giới hạn là 1024 MB. Nếu bạn broadcast các pixel với các tâm, các hiệu tạo thành một mảng `(N, K, 3)`: 24 byte cho mỗi cặp pixel và tâm, tức 526 MB khi $H \cdot W \cdot K$ lớn nhất, và bình phương của chúng cũng tốn thêm chừng ấy. Một mảng `(N, K)` kiểu `float64` nhỏ hơn ba lần, nhiều nhất 175 MB, nên đừng giữ quá năm mảng như vậy cùng lúc.
- **Tính khoảng cách không cần trục thứ ba.** Bình phương khai triển thành $\lVert x - c \rVert^2 = \lVert x \rVert^2 - 2 x \cdot c + \lVert c \rVert^2$. Số hạng ở giữa, tính cho mọi cặp cùng lúc, là một phép nhân ma trận. Hãy xem hai số hạng còn lại phụ thuộc vào gì. Các thư viện tính khoảng cách từng cặp theo cách này, vừa để nhanh vừa để đỡ tốn bộ nhớ.
- **Những cách khác cũng vừa.** Giới hạn thời gian khá rộng (gấp 30 lần lời giải mẫu), nên bạn cũng có thể xử lý pixel theo từng khối, hoặc lần lượt từng tâm và luôn giữ lại khoảng cách nhỏ nhất đã gặp. Nhưng với 256 tâm, điền ma trận `(N, K)` mỗi lần một cột cho một tâm chậm hơn phép nhân ma trận từ 15 đến 20 lần, gần chạm giới hạn.
- **Độ chính xác.** Dạng khai triển trừ những số lớn gần như triệt tiêu nhau, nên kém chính xác hơn dạng trực tiếp. Nó thậm chí có thể ra số hơi âm khi một pixel nằm đúng trên một tâm. Với `float64`, sai số nhỏ hơn rất nhiều so với các khoảng chênh trong những test này. Với `float32` thì không, và tổng các giá trị của một cụm có cả triệu pixel cũng không vừa trong 24 bit của `float32`.
- **Cụm rỗng.** Chia cho số lượng bằng 0 sẽ ra NaN. Nâng số lượng lên 1 thì tránh được NaN, nhưng lại đưa tâm về màu đen, `(0, 0, 0)`, mà không báo gì cả, và ở đó nó bắt đầu lấy các pixel tối. Các thư viện thường dời một tâm rỗng tới một pixel nào đó ở xa; ở đây nó đứng yên, để chỉ có một đáp án đúng.
- **Điểm xuất phát quan trọng.** K-means chỉ tìm được một cực tiểu địa phương của $J$, và đó là cực tiểu nào thì tuỳ vào các tâm ban đầu. Vì vậy ở đây chúng được cho sẵn. Trong thực tế, người ta chọn chúng ngẫu nhiên một cách có tính toán (k-means++), thường là làm lại vài lần.
