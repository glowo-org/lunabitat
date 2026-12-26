Trong các hệ thống thị giác mà bạn sẽ đọc, gần như không hệ thống nào bắt đầu từ con số không. Một mạng tìm vật thể, một mạng phân vùng ảnh, một mô hình đọc phim X-quang: tất cả đều khởi đầu bằng một **backbone**, tức là một mạng đã được người khác huấn luyện sẵn trên một bài toán lớn (thường nhất là một triệu bức ảnh của ImageNet), rồi đi tiếp từ các trọng số của nó, vì bài toán riêng của chúng thường có ít ảnh gắn nhãn. Dùng những gì mạng học được từ bài toán này cho một bài toán khác gọi là **học chuyển giao (transfer learning)**.

Mục tiêu của bài này là biết phần huấn luyện đi mượn ấy đáng giá bao nhiêu. Bạn có một backbone nhỏ và một ít ảnh của riêng mình. Backbone đã học sẵn được bao nhiêu phần trong bài toán của bạn, và nên để số ảnh ít ỏi ấy thay đổi nó đến mức nào?

![Backbone (xanh dương) đã được huấn luyện sẵn. Lớp cuối cũ của nó bị cắt bỏ (nét đứt), và một lớp mới cho các rune của bạn (cam) thế vào chỗ đó.](figure:borrowed)

## Các bức ảnh

Mỗi ảnh là một ảnh xám 32×32, vẽ một **rune**: 4 đến 6 nét thẳng nối các điểm kề nhau của một lưới 3×3 điểm, vẽ bằng phấn, nét sáng trên nền tối. Không có hai hình vẽ nào của cùng một rune giống hệt nhau. Các điểm của lưới xê dịch đôi chút, như khi viết tay. Kích thước (8 đến 17 điểm ảnh), bề rộng nét và ánh sáng thay đổi, rune bị kéo giãn hoặc co lại tối đa 15% theo mỗi trục và xoay tối đa 15° về một trong hai phía, còn tâm của nó nằm ở bất cứ đâu cách mọi mép ảnh ít nhất 10 điểm ảnh. Ảnh có nhiễu cảm biến, và quanh rune có 2 đến 5 nét thừa ngắn, đôi khi đè lên nó.

## Backbone

Có người đã huấn luyện một CNN nhỏ để phân biệt **200 rune**, trên 560 000 ảnh của chúng. Với ảnh mới của những rune đó, nó đoán đúng 99.2%. Lớp cuối của mạng, lớp cho mỗi rune trong 200 rune một điểm số, đã bị cắt bỏ. Phần còn lại là backbone: nó biến một ảnh thành 128 số, gọi là các **đặc trưng (feature)** của ảnh.

```python
x = image / 51 - 1                        # a uint8 picture (32, 32) as one channel: this scaling, no other
for l in 1, 2, 3, 4:
    x = relu(bn[l](conv3x3(x, K[l])))
    if l < 4:
        x = max_pool_2x2(x)               # 32 → 16 → 8 → 4
f = the largest value of each channel     # a global max pool: 128 numbers
```

- `conv3x3(x, K)` là `Conv2d` của PyTorch với kernel 3×3, phần đệm (padding) 1 và không có bias: một phép tương quan chéo (cross-correlation) giữ nguyên kích thước của bản đồ. `K[1]` có kích thước `(16, 1, 3, 3)`, `K[2]` là `(32, 16, 3, 3)`, `K[3]` là `(64, 32, 3, 3)` và `K[4]` là `(128, 64, 3, 3)`.
- `bn[l]` là một [lớp chuẩn hoá theo lô (batch normalisation)](concept:batch-normalization) ở dạng *đem ra dùng*, không phải ở dạng khi huấn luyện (*Batch Normalisation, by Hand and in a Deep Network*). Mỗi kênh có bốn số: hệ số nhân $\gamma$, độ dịch $\beta$, cùng trung bình động (running mean) $\mu$ và phương sai động (running variance) $\sigma^2$ mà lớp này đã ghi lại trong lúc backbone được huấn luyện. Với một giá trị $z$ của một kênh:

$$\mathrm{bn}(z) = \gamma \, \frac{z - \mu}{\sqrt{\sigma^2 + 10^{-5}}} + \beta$$

Đó chính là `nn.BatchNorm2d` ở chế độ `eval()`, với $\gamma$ là `.weight`, $\beta$ là `.bias`, $\mu$ là `.running_mean` và $\sigma^2$ là `.running_var`.

Bạn nhận backbone dưới dạng một mảng `float32` phẳng gồm 97 872 số, tên là `backbone`. Với từng khối theo thứ tự, mảng này chứa `K[l]` trải phẳng lần lượt theo từng hàng (row-major, đúng cách PyTorch lưu, nên đó chính là `conv.weight`), rồi đến $\gamma$, $\beta$, $\mu$ và $\sigma^2$ của khối đó:

```python
np.concatenate([K[1].ravel(), gamma[1], beta[1], mean[1], var[1], K[2].ravel(), gamma[2], beta[2], mean[2], var[2], ..., K[4].ravel(), gamma[4], beta[4], mean[4], var[4]])
```

Bốn khối chiếm lần lượt 208, 4736, 18 688 và 74 240 số.

## Các rune mới

Bạn còn nhận được một ít ảnh có nhãn của **20 rune mà backbone chưa từng thấy**. Mỗi test chọn hai mươi rune riêng và gán lại các số thứ tự lớp (class id) `0..19`. Bạn nộp một bộ phân loại dựa trên backbone, và bộ chấm chạy nó trên những ảnh bạn chưa thấy.

Mã của bạn chạy trên GPU của máy chấm trong một khoảng thời gian giới hạn, với numpy và PyTorch (`torch`, không có torchvision).
