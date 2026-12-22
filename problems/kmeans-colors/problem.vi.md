Một bức ảnh chụp có hàng chục nghìn màu khác nhau, nhưng thường chỉ cần vài màu là đủ để phân biệt các vùng của nó. **K-means** tìm ra một **bảng màu (palette)** như thế: $K$ màu, mỗi màu là trung bình của những điểm ảnh gần nó hơn mọi màu còn lại. Trong bài này, bạn chạy k-means trên các điểm ảnh của một bức ảnh, rồi tô mỗi điểm ảnh bằng màu của nó trong bảng màu.

Cách tô này gọi là **lượng tử hoá màu (colour quantisation)**; ảnh GIF rút xuống còn 256 màu cũng bằng cách đó. Còn bản đồ cho biết điểm ảnh nào nhận màu nào chính là cách phân vùng ảnh (segmentation) đơn giản nhất.

Các điểm ảnh là $N = H \cdot W$ điểm $x_i$ trong không gian RGB, và bảng màu bắt đầu từ các **tâm (centre)** cho sẵn $c_0, \dots, c_{K-1}$. Một **vòng lặp** của thuật toán Lloyd có hai bước, **gán (assign)** và **cập nhật (update)**.

![Một vòng lặp với $K = 3$, rồi tô màu; mỗi chấm là một điểm ảnh, đặt theo giá trị đỏ và xanh lục của nó (giá trị xanh lam của mọi điểm ảnh như nhau). Ba điểm ảnh màu xanh lục đã vào nhóm của $c_0$ nên bị tô đỏ: vòng lặp thứ hai sẽ sửa lại.](figure:iteration)

**Gán.** Mỗi điểm ảnh vào nhóm của tâm gần nó nhất, tính theo bình phương khoảng cách Euclid trên cả ba kênh màu. Chỉ số của tâm đó là nhãn (label) $\ell_i$ của điểm ảnh:

$$\ell_i = \arg\min_k \lVert x_i - c_k \rVert^2$$

Nếu có nhiều tâm cùng gần nhất (khoảng cách đúng bằng nhau), điểm ảnh chọn tâm có **chỉ số $k$ nhỏ nhất**.

**Cập nhật.** Mỗi tâm dời tới màu trung bình của những điểm ảnh vừa vào nhóm của nó. Gọi $S_k$ là tập các điểm ảnh có nhãn $k$:

$$c_k = \frac{1}{|S_k|} \sum_{i \in S_k} x_i$$

Tâm không có điểm ảnh nào thì **đứng yên**: nó ở lại vị trí hiện tại, không nhất thiết là vị trí ban đầu. Nó không bị loại bỏ, và có thể nhận được điểm ảnh ở một vòng lặp sau.

Chạy đúng `iters` vòng lặp, rồi **tô màu**: điểm ảnh $i$ của kết quả là tâm $c_k$ ứng với nhãn $k = \ell_i$ của nó, dùng nhãn của bước gán cuối cùng và tâm của bước cập nhật cuối cùng. Sau lần cập nhật cuối cùng không gán thêm lần nào nữa.

**Vì sao là hai bước này.** Cả hai đều dựa trên cùng một hàm chi phí (cost), là tổng bình phương sai số khi tô mỗi điểm ảnh bằng màu của tâm của nó:

$$J = \sum_i \lVert x_i - c_k \rVert^2 \quad \text{với } k = \ell_i$$

Khi các tâm cố định, tâm gần nhất là nhãn tốt nhất cho một điểm ảnh. Khi các nhãn cố định, trung bình là điểm có tổng bình phương khoảng cách tới các điểm ảnh của nó nhỏ nhất. Vì vậy không bước nào làm $J$ tăng, và vì chỉ có hữu hạn cách gán nhãn cho các điểm ảnh, sau một số vòng lặp các nhãn sẽ thôi thay đổi. Từ đó trở đi không còn gì di chuyển: dừng sớm ở thời điểm ấy cũng cho cùng kết quả như khi chạy đủ `iters` vòng lặp. Bảng màu cuối cùng phụ thuộc vào các tâm ban đầu, nên ở đây chúng được cho sẵn.

## Nhiệm vụ

```python
def solve(image: np.ndarray, centers: np.ndarray, iters: int) -> np.ndarray
```

- `image` có kích thước `(H, W, 3)`, dtype `uint8`, $1 \le H, W \le 1024$.
- `centers` có kích thước `(K, 3)`, dtype `float64`, $1 \le K \le 256$: các tâm ban đầu. Giá trị của chúng là số nguyên trong `[0, 255]`. Chúng thường là màu có trong ảnh, nhưng không bắt buộc, và có thể có hai tâm bằng nhau.
- $1 \le$ `iters` $\le 10$, và $H \cdot W \cdot K \le 2.3 \cdot 10^7$.
- Trả về ảnh đã tô: kích thước `(H, W, 3)`, dtype `float64`, không làm tròn. Hãy làm mọi phép tính bằng `float64`.

## Cách chấm

Mỗi giá trị phải lệch không quá $10^{-6} \cdot \max(1, |v|)$ so với giá trị $v$ của lời giải mẫu.

Trong các test, việc [làm tròn](concept:float-precision) không bao giờ quyết định một nhãn, nên mọi cách biến đổi công thức ở trên đều cho cùng các nhãn khi tính bằng `float64`. Những tâm cách một điểm ảnh đúng bằng nhau luôn có toạ độ nguyên, và với toạ độ nguyên thì `float64` tính chính xác tuyệt đối: chỉ số nhỏ nhất được chọn. Trong mọi trường hợp khác, tâm gần nhất hơn các tâm còn lại trên $10^{-4}$ về bình phương khoảng cách, còn sai số làm tròn luôn dưới $10^{-9}$.

## Ví dụ

```python
image = np.array([[[0, 0, 0], [20, 40, 0], [60, 120, 0], [100, 200, 0]]], np.uint8)   # 1 × 4 pixels
centers = np.array([[0, 0, 0], [20, 40, 0]], float)
solve(image, centers, 2)
# [[[10, 20, 0], [10, 20, 0], [80, 160, 0], [80, 160, 0]]]
```

Vòng lặp 1: chỉ điểm ảnh 0 gần tâm 0 nhất, nên các nhãn là `[0, 1, 1, 1]` và các tâm dời tới `(0, 0, 0)` và `(60, 120, 0)`.

Vòng lặp 2: điểm ảnh 1 giờ có bình phương khoảng cách `20² + 40² = 2000` tới tâm 0 và `40² + 80² = 8000` tới tâm 1, nên nó vào nhóm của tâm 0. Các nhãn là `[0, 0, 1, 1]` và các tâm dời tới `(10, 20, 0)` và `(80, 160, 0)`, chính là các màu của kết quả.

Với `iters = 1`, đáp án sẽ là `[[[0, 0, 0], [60, 120, 0], [60, 120, 0], [60, 120, 0]]]`: điểm ảnh 1 giữ nhãn của bước gán cuối cùng, dù lúc này tâm 0 gần nó hơn.

## Ghi chú

- Một vòng lặp Python qua từng điểm ảnh thì quá chậm: có test gán một triệu điểm ảnh mười lần, và có test khoảng $90\,000$ điểm ảnh với 256 tâm. Hãy tính khoảng cách từ mọi điểm ảnh tới mọi tâm cùng một lúc, thành một ma trận `(N, K)`.
- Giới hạn bộ nhớ là 1024 MB. Dùng [broadcasting](concept:broadcasting) để trừ các điểm ảnh cho các tâm theo từng kênh màu sẽ tạo ra một mảng hiệu `(N, K, 3)`, lên tới 526 MB, và bình phương của chúng tốn thêm chừng ấy nữa; một mảng `(N, K)` chỉ bằng một phần ba mảng hiệu đó. Hãy khai triển bình phương trước: không số hạng nào của nó cần đến trục thứ ba. Với `float64`, dạng này đủ chính xác cho bài này, còn với `float32` thì không.
- Với một tâm không có điểm ảnh nào, trung bình là 0 chia cho 0, ra NaN. Nâng số lượng lên 1 thì không còn NaN, nhưng lại đưa tâm về màu đen, `(0, 0, 0)`, và ở đó nó lấy mất các điểm ảnh tối của những tâm khác.
