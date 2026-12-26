---
title: Mô hình phát hiện của riêng bạn
---
Các bức ảnh đã trở lại. Bạn có 1000 ảnh huấn luyện, mỗi ảnh có từ không đến sáu ký hiệu, kèm hộp và lớp của từng ký hiệu, và 400 ảnh kiểm tra. Lần này không ai đưa sẵn các số thô nữa: bạn huấn luyện chính cái mạng cho ra chúng, rồi trả về các phát hiện của nó.

## Thử những gì bạn đã có

Trước khi viết gì mới, hãy xem mạng ở checkpoint 1 làm được gì với những ảnh này. Tải test mẫu của checkpoint này về: tệp `.npz` có các hộp thật của ảnh kiểm tra trong `_test_boxes`, `_test_classes` và `_test_image`. Huấn luyện lời giải checkpoint 1 của bạn với ký hiệu đầu tiên trong danh sách của mỗi ảnh huấn luyện, bỏ qua các ảnh không có ký hiệu nào. Rồi:

1. vẽ hộp của nó lên vài ảnh kiểm tra có một ký hiệu, và vài ảnh có bốn ký hiệu;
2. biến các câu trả lời của nó thành phát hiện, mỗi ảnh một hàng, lấy xác suất của lớp làm điểm tin cậy, rồi tính điểm của test.

<!-- page -->

Nếu đã chạy thí nghiệm, bạn đã thấy đại khái như sau. Điểm của test là 0.002. Ngay cả với những ảnh chỉ có một ký hiệu, khoảng năm đến bảy lần hộp mới đạt IoU 0.5 một lần.

Hãy nhìn xem hộp nằm ở đâu khi nó sai. Nó không nằm trên một ký hiệu khác: nó nằm *giữa* các ký hiệu. Khi có bốn câu trả lời đúng mà không biết người ta muốn câu nào, phép hồi quy chọn khoảng giữa của chúng, và khoảng giữa của bốn hộp là một hộp chẳng chứa gì. Phần lớn ảnh huấn luyện của nó có nhiều ký hiệu, nên nó đã quen trả lời như vậy, kể cả khi chỉ có một ký hiệu.

## Dạy cho các ô

Checkpoint 2 đã nói mười con số của một ô có nghĩa gì. Huấn luyện thì đi theo chiều ngược lại: với mỗi ảnh huấn luyện, đáng lẽ mỗi ô trong 144 ô phải nói gì?

- **Ô chịu trách nhiệm (responsible cell).** Ký hiệu có hộp với tâm $(x_c, y_c)$ thuộc về ô ở hàng $i = \lfloor y_c / 8 \rfloor$ và cột $j = \lfloor x_c / 8 \rfloor$. Trong các ảnh này, không có hai ký hiệu nào có tâm nằm trong cùng một ô.
- **Ô đó phải nói gì.** Objectness bằng 1, tâm và kích thước của hộp, và lớp. Viết theo các số của checkpoint 2, với hộp rộng $w$ và cao $h$:

$$\sigma(t_x) = \frac{x_c}{8} - j \qquad \sigma(t_y) = \frac{y_c}{8} - i \qquad t_w = \ln\frac{w}{24} \qquad t_h = \ln\frac{h}{24}$$

- **Mọi ô còn lại.** Objectness bằng 0, thế thôi. Không có hộp hay lớp nào để so với chín số còn lại của chúng, nên ta không đòi hỏi gì ở các số đó.

Vì vậy hàm mất mát (loss) có ba phần: objectness, tính ở mọi ô; hộp và lớp, chỉ tính ở các ô chịu trách nhiệm. Dùng hàm mất mát nào và cho mỗi phần trọng số bao nhiêu là tuỳ bạn.

## Nhiệm vụ

```python
def solve(train_images: np.ndarray, train_boxes: np.ndarray, train_classes: np.ndarray, train_image: np.ndarray, test_images: np.ndarray) -> np.ndarray
```

- `train_images` có kích thước `(1000, 96, 96)`, kiểu `uint8`.
- `train_boxes` có kích thước `(G, 4)`, kiểu `float32`: hộp `[x1, y1, x2, y2]` của mọi ký hiệu trong mọi ảnh huấn luyện, khoảng 3200 hộp. `train_classes` có kích thước `(G,)`: số thứ tự lớp của chúng, `0..4`.
- `train_image` có kích thước `(G,)`: chỉ số của ảnh huấn luyện chứa mỗi hộp, `0..999`, đã sắp xếp: các hộp của ảnh 0 đứng trước. Ảnh không có ký hiệu thì không có hộp nào.
- `test_images` có kích thước `(400, 96, 96)`, kiểu `uint8`, vẽ theo cùng một cách.
- Huấn luyện một mạng ngay trong `solve` và trả về các phát hiện trên ảnh kiểm tra trong một mảng số thực kích thước `(K, 7)`, mỗi hàng là `[picture, class, score, x1, y1, x2, y2]`, theo thứ tự nào cũng được. Mỗi ảnh được có nhiều nhất **100** phát hiện; chỉ cần một ảnh có nhiều hơn là cả câu trả lời không được chấm điểm (WA).

Có thể dùng numpy và PyTorch (`torch`, không có torchvision). Hãy huấn luyện trên `torch.device("cuda")`.

## Cách chấm

Như ở checkpoint 2: điểm của một test là trung bình của mAP ở IoU 0.5 và ở IoU 0.75, ghi theo phần nghìn, và một test đạt khi điểm của nó ít nhất là **0.85**.

`solve` có **60 giây** cho mỗi test, tính theo thời gian thực, cho mọi việc: chuyển dữ liệu lên GPU, huấn luyện, dự đoán, giải mã và NMS. Giới hạn bộ nhớ là 6 GB RAM. Có 2 test, chạy lần lượt trong cùng một tiến trình.

Huấn luyện trên GPU không lặp lại được chính xác: cùng một đoạn mã, mỗi lần chạy cho điểm chênh nhau khoảng một phần trăm. Hãy chừa cho mình một khoảng dư.

## Ví dụ

Những gì phải học từ một ký hiệu. Hộp của nó là `[30.0, 11.0, 54.0, 23.0]`, nên $x_c = 42$, $y_c = 17$, $w = 24$ và $h = 12$.

- Ô chịu trách nhiệm ở hàng $i = \lfloor 17 / 8 \rfloor = 2$ và cột $j = \lfloor 42 / 8 \rfloor = 5$.
- $\sigma(t_x)$ phải bằng $42 / 8 - 5 = 0.25$ và $\sigma(t_y)$ phải bằng $17 / 8 - 2 = 0.125$.
- $t_w$ phải bằng $\ln(24 / 24) = 0$ và $t_h$ phải bằng $\ln(12 / 24) = -0.6931$.

## Ghi chú

- Hàm giải mã (decoder) ở checkpoint 2 dùng lại được nguyên vẹn, kể cả ngưỡng cắt và NMS, nếu mạng của bạn cho ra đúng mười số đó ở mỗi ô. Bạn có thể chọn đầu ra khác hay cách mã hoá khác: bộ chấm chỉ xem các phát hiện.
- Hãy mã hoá các hộp huấn luyện thành giá trị đích (target), viết dưới dạng những số thô mà một mạng hoàn hảo sẽ cho ra: $t_o$ lớn, và với mỗi độ lệch trong ô là số $t$ có sigmoid bằng độ lệch đó. Giải mã chúng bằng hàm của checkpoint 2, rồi so với các hộp ban đầu. Bạn phải nhận lại đúng các hộp đó, chỉ sai khác do làm tròn. Đây là cách rẻ nhất để phát hiện việc đổi nhầm hàng với cột trong giá trị đích, và không cần đến mạng nào.
- Trong 144 ô chỉ có khoảng 3 ô chịu trách nhiệm cho một ký hiệu, nên một mạng nói "ở đây không có gì" ở mọi ô vẫn đúng gần như khắp nơi, và mất mát objectness của nó trông vẫn ổn. Khi bài nộp có điểm gần bằng 0, hãy xem từng phần của hàm mất mát, và xem trong một ảnh huấn luyện có bao nhiêu ô vượt một nửa.
- Một ô phải nhìn thấy trọn ký hiệu thì mới biết nó lớn bao nhiêu. Sau ba phép gộp (pooling) 2×2, trước mỗi phép có một phép tích chập (convolution) 3×3, một ô của bản đồ 12×12 nhìn thấy 22 điểm ảnh của ảnh. Mỗi phép tích chập 3×3 thêm vào ở độ phân giải đó cho thêm 16, mà ký hiệu lớn nhất rộng 42 điểm ảnh.
- Lời giải mẫu mất khoảng 6 giây cho mỗi test và đạt điểm khoảng 0.95.
- Trang kết quả vẽ những ảnh kiểm tra mà bạn sai nhiều nhất.
