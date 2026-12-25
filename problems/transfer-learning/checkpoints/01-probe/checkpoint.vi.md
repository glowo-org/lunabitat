---
title: Hai mươi rune mới
---
Hai mươi rune mà backbone chưa từng thấy, vẽ bằng phấn, **mỗi rune năm ảnh**: 100 ảnh huấn luyện. Dữ liệu có nhãn chỉ có chừng đó. Ở đây bạn sẽ biết với ít dữ liệu như vậy, các đặc trưng (feature) của backbone đưa bạn đi được bao xa.

## Thử những gì bạn đã có

Trước khi đụng đến backbone, hãy xem 100 ảnh làm được gì khi không có nó. Tải test mẫu của checkpoint này về: tệp `.npz` có 100 ảnh huấn luyện, và 1000 ảnh kiểm tra kèm nhãn trong `_test_images` và `_test_labels` để bạn đo.

Hãy huấn luyện một CNN **từ đầu (from scratch)** trên 100 ảnh đó, như trong *From a Linear Classifier to a CNN*:

- mạng: đúng kiến trúc của backbone, với trọng số mới do PyTorch tạo ngẫu nhiên (bốn khối gồm `Conv2d(…, 3, padding=1, bias=False)`, `BatchNorm2d` và ReLU, có 16, 32, 64 và 128 kênh, một phép gộp lấy giá trị lớn nhất (max pool) 2×2 sau mỗi khối trong ba khối đầu, và một phép lấy giá trị lớn nhất trên toàn bản đồ (global max pool)), cuối cùng là một `nn.Linear(128, 20)`;
- cách huấn luyện: `AdamW` với lịch `OneCycleLR` có tốc độ học (learning rate) cao nhất là 0.002, các lô (batch) 32 ảnh, 100 epoch, mỗi lô được dịch vòng (roll) một đoạn ngẫu nhiên, tối đa 4 điểm ảnh theo mỗi hướng.

Sau đó đo độ chính xác trên 100 ảnh huấn luyện và trên 1000 ảnh kiểm tra, rồi thử làm tốt hơn: thêm epoch, mạng rộng hơn, tốc độ học khác.

<!-- page -->

Nếu đã chạy thử, bạn thấy đại khái như sau.

- **Mạng thuộc 100 ảnh của nó, và gần như chỉ có thế**: ảnh huấn luyện nào cũng đúng, còn ảnh kiểm tra chỉ đúng khoảng 60% đến 70%.
- **Chỉnh cách huấn luyện thì kết quả khá hơn, nhưng phải chỉnh rất nhiều.** Mạng đơn tốt nhất huấn luyện được từ đầu đạt 89% đến 92%, với số epoch gấp ba, các lô 16 ảnh, tốc độ học 0.01 và hệ số suy giảm trọng số (weight decay) gấp ba mươi lần mức mặc định của PyTorch.

Không có gì trong 100 ảnh nói rằng một rune có góc hơi lệch chỗ vẫn là rune đó, hay một nét thừa không thuộc về rune. Mạng chỉ học được điều đó từ các ví dụ, và backbone đã xem 560 000 ảnh. Điều nó phải học từ chừng ấy ảnh không chỉ là 200 rune của nó, mà còn là một nét vẽ trông thế nào, các nét gặp nhau ra sao, và cái gì cần bỏ qua.

## Một bộ phân loại trên những đặc trưng đi mượn

Vậy hãy để nguyên backbone, và chỉ huấn luyện phần đứng sau nó. Bộ chấm có mạng sau:

```python
f = backbone(image)        # the 128 features, computed as the overview says, with the weights you were given
z = f @ W + c              # 20 class scores; the prediction is argmax(z)
```

`W` có kích thước `(128, 20)` và `c` có kích thước `(20,)`. Đó là những số duy nhất bộ chấm chưa có, và bạn sẽ nộp chúng. Một lớp tuyến tính huấn luyện trên các đặc trưng của một mạng bị **đóng băng (frozen)**, tức là giữ nguyên trọng số, được gọi là một **bộ dò tuyến tính (linear probe)**.

## Nhiệm vụ

```python
def solve(backbone: np.ndarray, train_images: np.ndarray, train_labels: np.ndarray) -> np.ndarray
```

- `backbone` có kích thước `(97872,)`, kiểu `float32`: các trọng số của backbone, xếp theo thứ tự nêu ở trang mở đầu.
- `train_images` có kích thước `(100, 32, 32)`, kiểu `uint8`: mỗi rune 5 ảnh, đã xáo trộn. `train_labels` có kích thước `(100,)`: số thứ tự lớp (class id) của các ảnh, `0..19`.
- Trả về một mảng số thực kích thước `(129, 20)`: các hàng `0..127` là `W`, hàng cuối là `c`.

Có thể dùng numpy và PyTorch (`torch`, không có torchvision). Máy chấm có một RTX 5060 Ti 16 GB, dù checkpoint này gần như không cần đến nó.

## Cách chấm

Mỗi test có 1000 ảnh kiểm tra được giấu đi, mỗi rune 50 ảnh, vẽ theo cùng một cách với các ảnh huấn luyện của test đó. Bộ chấm dùng backbone tính các đặc trưng `f` của từng ảnh, bằng numpy và float64, rồi tính

```python
z = f @ weights[:128] + weights[128]
```

và lấy `argmax(z)`. Một test đạt khi đúng ít nhất **93%** trong 1000 ảnh. Có 3 test, mỗi test có hai mươi rune riêng, và `solve` có **20 giây** cho mỗi test. Giới hạn bộ nhớ là 6 GB RAM.

Tệp `.npz` của test mẫu có nhiều thứ hơn một test được giấu: ngoài `_test_images` và `_test_labels`, còn có các đặc trưng do chính bộ chấm tính cho ảnh của test mẫu, `_train_features` kích thước `(100, 128)` và `_test_features` kích thước `(1000, 128)`.

## Ví dụ

Một giá trị đi qua một lớp chuẩn hoá của backbone. Với $\gamma = 1.5$, $\beta = 0.1$, trung bình động (running mean) $0.5$ và phương sai động (running variance) $0.25$, giá trị $z = 2$ trở thành

$$1.5 \cdot \frac{2 - 0.5}{\sqrt{0.25 + 0.00001}} + 0.1 = 4.59991$$

## Ghi chú

- **Kiểm tra việc nạp trọng số trước khi huấn luyện bất cứ thứ gì.** Dựng backbone thành một module PyTorch, chép các số vào, rồi so các đặc trưng nó tính cho ảnh huấn luyện của test mẫu với `_train_features`. Chúng phải khớp nhau đến ba hoặc bốn chữ số (bộ chấm tính bằng float64, PyTorch bằng float32). Nếu không khớp, hãy xem lại cách đổi thang giá trị của ảnh, thứ tự bốn vectơ của mỗi lớp chuẩn hoá, và xem mô hình đã ở chế độ `eval()` chưa.
- Một module luôn ở chế độ huấn luyện cho đến khi bạn gọi `model.eval()`. Ở chế độ huấn luyện, `BatchNorm2d` bỏ qua trung bình động và phương sai động bạn đã nạp, và chuẩn hoá bằng trung bình và phương sai của chính lô nó đang nhận. Ở đây lỗi này không gây hại nhiều; ở chỗ khác thì đừng trông chờ như vậy.
- Các đặc trưng không bao giờ thay đổi, nên chỉ cần tính một lần: mọi thứ được huấn luyện trong checkpoint này đều huấn luyện trên một mảng kích thước `(100, 128)`.
- `nn.Linear(128, 20)` lưu trọng số với kích thước `(20, 128)`. Bộ chấm cần `W` có kích thước `(128, 20)`: hãy chuyển vị (transpose), đừng dùng reshape.
- Bộ chấm chỉ thấy 2580 số chứ không biết bạn tìm ra chúng bằng cách nào. Lời giải mẫu huấn luyện một [hồi quy softmax (softmax regression)](concept:softmax-and-cross-entropy), bắt đầu từ trọng số 0, trên các đặc trưng để nguyên, và đạt khoảng 98%.
- Trang kết quả vẽ những ảnh kiểm tra mà lớp của bạn đoán sai, và hai dãy ảnh so sánh các điểm ảnh của một ảnh với các đặc trưng của nó. Hãy xem hai dãy đó cả khi bạn đã đạt.
