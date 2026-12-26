---
title: Mạng encoder-decoder
---
Mạng phân vùng nhận một bức ảnh và trả về, với mỗi điểm ảnh, một điểm số cho từng lớp. Ở giữa một hình tròn, đường viền, thứ phân biệt nó với hình vuông, có thể ở cách đó cả chục điểm ảnh. Một phép tích chập (convolution) 3×3 chỉ nhìn xa hơn đầu vào của nó một điểm ảnh, nên nếu xếp chồng nhiều phép như vậy ở độ phân giải đầy đủ, tầm nhìn rộng ra rất chậm, mà phép nào cũng phải tính trên cả 4096 điểm ảnh.

Thiết kế kinh điển vừa nhìn được xa, vừa trả lời cho từng điểm ảnh là **encoder-decoder**:

- **encoder** là phần thân của một bộ phân loại: các khối tích chập, giữa hai khối là một phép gộp lấy giá trị lớn nhất (max pooling) 2×2. Mỗi phép gộp thu bản đồ còn một nửa mỗi chiều, 64 → 32 → 16 → 8, nên các phép tích chập sau đó nhìn xa gấp đôi mà chỉ tốn một phần tư công tính. Càng đi xuống, số kênh càng tăng;
- **decoder** đi ngược trở lên: tăng gấp đôi cạnh của bản đồ (`nn.Upsample`, hoặc tích chập chuyển vị, transposed convolution), tích chập, rồi lặp lại, 8 → 16 → 32 → 64;
- cuối cùng, một phép tích chập 1×1 biến các kênh của mỗi điểm ảnh thành $K$ điểm số, mỗi lớp một số.

Huấn luyện chính là phân loại từng điểm ảnh: hàm mất mát (loss) là [cross-entropy](concept:softmax-and-cross-entropy) giữa $K$ điểm số của một điểm ảnh và lớp đúng của nó, lấy trung bình trên mọi điểm ảnh của lô (batch). Lớp được dự đoán của một điểm ảnh là lớp có điểm số cao nhất.

## Nhiệm vụ

```python
def solve(train_images: np.ndarray, train_masks: np.ndarray, test_images: np.ndarray) -> np.ndarray
```

- `train_images` có kích thước `(800, 64, 64)`, kiểu `uint8`: 800 cảnh.
- `train_masks` có kích thước `(800, 64, 64)`, kiểu `uint8`: lớp của từng điểm ảnh. `0` là nền, `1` hình tròn, `2` hình vuông, `3` ngôi sao, nên $K = 4$.
- `test_images` có kích thước `(200, 64, 64)`, kiểu `uint8`: các cảnh được tạo theo cùng một cách.
- Huấn luyện một mạng ngay trong `solve` và trả về một mảng số nguyên kích thước `(200, 64, 64)`: lớp của từng điểm ảnh trong từng cảnh kiểm tra.

Một cảnh có nhiều nhất 4 hình (gần như luôn có từ 2 hình trở lên), mỗi hình rộng khoảng 13 đến 30 điểm ảnh; mép ảnh có thể cắt mất một chút của một hình. Mỗi điểm ảnh thuộc trọn về một thứ: điểm ảnh là một phần của một hình khi tâm của nó nằm bên trong đường viền, và khi đó nó có đúng màu xám của hình ấy, không pha trộn. Trước khi thêm nhiễu, một hình sáng hơn hoặc tối hơn mọi thứ nó chạm vào ít nhất 20% dải mức xám, nên ranh giới nào cũng nhìn thấy được. Các hình có thể chạm nhau và đè lên nhau một chút; hình vẽ sau nằm trên.

Có thể dùng numpy và PyTorch (`torch`, không có torchvision). Máy chấm có một RTX 5060 Ti 16 GB: hãy huấn luyện trên `torch.device("cuda")`.

## Cách chấm

Với mỗi lớp $c$, tính gộp trên cả 200 cảnh kiểm tra của một test:

$$
\mathrm{IoU}_c = \frac{\text{số điểm ảnh mà cả bạn và đáp án đều cho là } c}{\text{số điểm ảnh mà ít nhất một bên cho là } c}
$$

Một test đạt khi **trung bình của bốn IoU ít nhất là 0.93**. (Lớp không xuất hiện cả ở bài của bạn lẫn ở đáp án sẽ được tính là 1; với 200 cảnh thì điều đó không xảy ra.) Trang kết quả hiện IoU trung bình của mỗi test theo phần nghìn, như thể đó là một số đếm: 0.957 hiện thành 957/1000 "đúng" (đây không phải số điểm ảnh), và cả ba test cộng lại thành, chẳng hạn, 2871/3000.

`solve` có **120 giây** cho mỗi test, tính theo thời gian thực, cho mọi việc: chuyển dữ liệu lên GPU, huấn luyện và dự đoán. Giới hạn bộ nhớ là 6 GB RAM. Có 3 test, chạy lần lượt trong cùng một tiến trình.

Tệp `.npz` của test mẫu có cả mặt nạ (mask) thật của test đó (`_test_masks`), nên bạn có thể đo mạng của mình trước khi nộp. Huấn luyện trên GPU không lặp lại được chính xác: cùng một đoạn mã, mỗi lần chạy cho kết quả chênh nhau vài phần nghìn. Hãy chừa cho mình một khoảng dư.

## Ghi chú

- Lời giải mẫu gộp ba lần, xuống tới 8×8, rồi đi ngược lên qua ba bước. Ở mỗi mức, nó có hai phép tích chập 3×3, sau mỗi phép là [chuẩn hoá theo lô (batch normalisation)](concept:batch-normalization) và ReLU; nó bắt đầu với 32 kênh và tăng gấp đôi số kênh sau mỗi lần gộp. Nó huấn luyện 40 epoch, mất khoảng 15 giây cho mỗi test khi GPU rảnh, và đạt khoảng 0.97.
- `F.cross_entropy` nhận điểm số dạng `(B, K, H, W)` và mặt nạ dạng `(B, H, W)` chứa số thứ tự lớp kiểu `long`, và tự lấy trung bình trên cả lô và mọi điểm ảnh.
- Những gì giúp mạng CNN của *From a Linear Classifier to a CNN* học nhanh thì ở đây vẫn đúng: chuẩn hoá đầu vào, chuẩn hoá bên trong mạng, giữ cả 800 cảnh trên GPU trong một tensor và lấy các lô bằng cách đánh chỉ số vào tensor đó.
- Nếu bạn tăng cường dữ liệu (data augmentation), ảnh bị biến đổi thế nào thì mặt nạ của nó cũng phải biến đổi đúng như thế.
- Trang kết quả vẽ những cảnh kiểm tra bạn sai nhiều nhất và đánh dấu mọi điểm ảnh sai. Hãy xem các dấu đó nằm *ở đâu*, kể cả khi bạn đã đạt.
