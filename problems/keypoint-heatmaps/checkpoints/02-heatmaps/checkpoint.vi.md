---
title: Vẫn những góc đó, lần thứ hai
---
Vẫn những tấm thẻ đó, vẽ theo cùng một cách: 1000 ảnh huấn luyện mới và 500 ảnh kiểm tra mới. Chỉ một điều thay đổi, đó là ngưỡng:

- giờ một góc chỉ được tính là tìm thấy khi điểm của bạn cách góc thật không quá **nửa điểm ảnh**, và phải tìm thấy **85%** số góc.

Ứng dụng quét tài liệu cần độ chính xác này. Nó nắn phẳng trang giấy bằng một phép biến đổi homography tính từ bốn góc, và với một tấm thẻ rộng 30 điểm ảnh, chỉ cần các góc sai hai điểm ảnh là các dòng chữ đã nghiêng thấy rõ.

## Thử những gì bạn đã có

Trước khi viết gì mới, hãy xem mạng ở checkpoint 1 còn cách ngưỡng này bao xa. Tải test mẫu của checkpoint này về (tệp `.npz` có các góc thật của ảnh kiểm tra trong `_test_points`) và huấn luyện nguyên lời giải của bạn trên đó. Rồi:

1. đếm số góc kiểm tra mà nó đặt đúng trong phạm vi 0.5 điểm ảnh;
2. so sai số trung vị trên các ảnh kiểm tra với sai số trung vị trên các ảnh đã dùng để huấn luyện;
3. huấn luyện với số epoch gấp đôi, rồi so lại hai số đó.

<!-- page -->

Nếu đã chạy thí nghiệm, bạn đã thấy đại khái như sau. Trong 25 góc kiểm tra chỉ có khoảng một góc nằm trong phạm vi nửa điểm ảnh. Sai số trung vị là 2 điểm ảnh trên ảnh kiểm tra và nửa điểm ảnh trên ảnh huấn luyện; khi số epoch gấp đôi, số thứ hai giảm còn 0.15 còn số thứ nhất không nhúc nhích. Mạng học thuộc lòng 1000 ảnh của nó, và điều đó không giúp gì cho ảnh mới.

Thêm các bản lật gương và các bản dịch đi của ảnh thì có đỡ hơn, nhưng ngay cả với số epoch gấp mười, mạng này vẫn không tới được ngưỡng. Vấn đề không nằm ở những gì các lớp tích chập (convolution) nhìn thấy, mà ở cách đọc câu trả lời ra từ chúng.

## Mỗi góc một bản đồ

Bản đồ đặc trưng (feature map) cuối cùng trong mạng của bạn vốn đã là một bản đồ của bức ảnh: đặc trưng nào phản hồi với góc trên bên trái thì phản hồi *ở đúng ô có góc đó*. Vậy hãy để đầu ra cũng là bản đồ: mỗi góc một bản đồ, cao ở nơi có góc và thấp ở mọi nơi khác. Một bản đồ như thế gọi là **heatmap** (bản đồ nhiệt). Một phép tích chập 1×1 biến các bản đồ đặc trưng cuối cùng thành bốn heatmap, và cả mạng chỉ gồm các phép tích chập, từ đầu đến cuối.

Việc còn lại là đọc ra một vị trí từ heatmap $h$ có $H$ hàng và $W$ cột. Ô có giá trị lớn nhất chỉ cho biết vị trí chính xác tới một ô. **Soft-argmax** dùng cả bản đồ: lấy [softmax](concept:softmax-and-cross-entropy) trên các ô của nó, rồi tính vị trí trung bình.

$$
p[i, j] = \frac{\exp(h[i, j])}{\sum_{k, l} \exp(h[k, l])} \qquad \text{softmax trên cả } H \cdot W \text{ ô của một bản đồ}
$$

$$
\hat{x} = \sum_{i, j} p[i, j] \cdot j \qquad \hat{y} = \sum_{i, j} p[i, j] \cdot i \qquad \text{cả hai tổng đều lấy trên mọi ô}
$$

$p$ cho mỗi ô một xác suất ($i$ là hàng, $j$ là cột), và trung bình $(\hat{x}, \hat{y})$ hiếm khi là một cặp số nguyên. Mọi bước đều lấy được đạo hàm, nên hàm mất mát (loss) có thể so thẳng $(\hat{x}, \hat{y})$ với góc thật.

Heatmap có thể thô hơn ảnh, khi mạng đã gộp (pooling) ở giữa chừng. Ở một bản đồ có bước (stride) $s$, ô $j$ phủ các điểm ảnh $s \cdot j \ldots s \cdot j + s - 1$, nên tâm của nó nằm ở toạ độ điểm ảnh $s \cdot j + (s - 1)/2$.

## Nhiệm vụ

```python
def solve(train_images: np.ndarray, train_points: np.ndarray, test_images: np.ndarray) -> np.ndarray
```

Giống hệt checkpoint 1:

- `train_images` có kích thước `(1000, 96, 96)`, kiểu `uint8`.
- `train_points` có kích thước `(1000, 4, 2)`, kiểu `float32`: bốn góc của từng ảnh huấn luyện, theo thứ tự trên bên trái, trên bên phải, dưới bên phải, dưới bên trái, mỗi góc là `(x, y)`.
- `test_images` có kích thước `(500, 96, 96)`, kiểu `uint8`, vẽ theo cùng một cách.
- Huấn luyện một mạng ngay trong `solve` và trả về một mảng số thực kích thước `(500, 4, 2)`: các góc của từng ảnh kiểm tra, theo cùng thứ tự, mỗi góc là `(x, y)`.

Có thể dùng numpy và PyTorch (`torch`, không có torchvision). Hãy huấn luyện trên `torch.device("cuda")`.

## Cách chấm

Một góc được tính là tìm thấy khi điểm của bạn cách góc thật không quá **0.5 điểm ảnh**. Một test đạt khi tìm thấy ít nhất **85%** trong 2000 góc của nó. `solve` có **90 giây** cho mỗi test, tính theo thời gian thực, cho mọi việc. Giới hạn bộ nhớ là 6 GB RAM. Có 3 test, chạy lần lượt trong cùng một tiến trình.

Huấn luyện trên GPU không lặp lại được chính xác: cùng một đoạn mã, mỗi lần chạy cho kết quả chênh nhau tới một phần trăm. Hãy chừa cho mình một khoảng dư.

## Ví dụ

Một heatmap 3×3, đủ nhỏ để tính tay. Lấy $h = \log(w)$ với

```
w = [[1, 1, 1],
     [1, 4, 2],
     [1, 1, 1]]
```

Softmax của $h$ là $p = w / 13$. Các cột của $p$ có tổng $3/13, 6/13, 4/13$ và các hàng có tổng $3/13, 7/13, 3/13$, nên

$$
\hat{x} = \frac{0 \cdot 3 + 1 \cdot 6 + 2 \cdot 4}{13} = 1.0769 \qquad \hat{y} = \frac{0 \cdot 3 + 1 \cdot 7 + 2 \cdot 3}{13} = 1.0
$$

Ô lớn nhất nằm ở hàng 1, cột 1, và ô nặng hơn ở bên phải nó kéo kết quả lệch một chút về phía đó. Nếu đây là một heatmap có bước 2, điểm tương ứng trong ảnh sẽ là $(2 \cdot 1.0769 + 0.5, 2 \cdot 1.0 + 0.5) = (2.654, 2.5)$.

## Ghi chú

- Argmax cứng (hard argmax), tức là lấy ô có giá trị lớn nhất, không thể đạt, dù heatmap tốt đến đâu. Điểm ảnh nguyên mà nó trả về chỉ đủ gần khi góc nằm trong hình tròn bán kính 0.5 quanh tâm điểm ảnh, và hình tròn đó chiếm $\pi/4$ = 78.5% điểm ảnh.
- Soft-argmax có thể đặt một điểm vào giữa các ô, nhưng chỉ chính xác đến mức giá trị của các ô cho phép. Bản đồ 12×12 quá thô với ngưỡng này, còn bản đồ có độ phân giải bằng nửa ảnh là đủ mịn.
- Nhưng mỗi ô cũng phải nhìn được xa: chính những gì ở xung quanh cho biết một góc là của tấm thẻ hay của một nét thừa, và là góc nào trong bốn góc. Phép gộp cho mỗi ô một tầm nhìn rộng, đổi lại là một bản đồ thô. Bạn có thể có cả hai: sau khi gộp, hãy tăng độ phân giải trở lại (upsample), và trước phép tích chập tiếp theo, ghép mỗi bản đồ vừa tăng với bản đồ cùng kích thước ở chiều đi xuống, theo chiều kênh.
- Softmax tính riêng trên các ô của từng bản đồ: $p$ phải có tổng bằng 1 với mỗi ảnh và mỗi góc. Tính nhầm chiều thì không có lỗi nào hiện ra, chỉ là các điểm bị sai.
- 1000 ảnh là không nhiều. Tấm thẻ lật gương vẫn là một tấm thẻ, nhưng góc trên bên trái của nó đã thành góc trên bên phải.
- Lời giải mẫu mất khoảng 17 giây cho mỗi test khi GPU rảnh và tìm được khoảng 93% số góc.
- Hãy so điểm của soft-argmax với góc thật bằng mất mát L1, tính theo điểm ảnh. Sai số bình phương đẩy một điểm càng yếu khi điểm đó càng gần đích: huấn luyện theo cách đó, lời giải mẫu chỉ tìm được khoảng ba phần tư số góc.
