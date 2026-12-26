---
title: Hai mươi lớp
---
Ở đây bạn huấn luyện một mạng hai mươi lớp (layer), lúc đầu không có chuẩn hoá theo lô (batch normalisation), sau đó thì có. Mỗi ảnh có một ký hiệu (glyph) như trong *From a Linear Classifier to a CNN*: mười ký hiệu vẽ bằng nét sáng (dấu cộng, vòng tròn, mũi tên, …), nằm ở bất cứ đâu trên nền tối hơn cỡ 28×28, lẫn với vài nét nhiễu (clutter) ngắn, dưới ánh sáng không đều và có nhiễu cảm biến. Có 4000 ảnh huấn luyện, mỗi ký hiệu 400 ảnh, và các số thứ tự lớp (class id) `0..9` được gán lại cho các ký hiệu trong mỗi test.

## Mạng đã cho sẵn

Lần này bạn không thiết kế mạng. Bộ chấm có sẵn một mạng, và bạn nộp các trọng số của nó. Với một ảnh, mạng này tính:

```python
x = image / 51 - 1                            # a uint8 picture (28, 28) as one channel: mean about 0, spread about 1
for l in 1, 2, ..., 20:
    x = relu(a[l] * conv3x3(x, K[l]) + b[l])
    if l == 6 or l == 13:
        x = max_pool_2x2(x)                   # 28 → 14 → 7
f = the largest value of each channel         # a global max pool: 16 numbers
z = f @ W + c                                 # 10 class scores; the prediction is argmax(z)
```

- `conv3x3(x, K)` là `Conv2d` của PyTorch với kernel 3×3, phần đệm (padding) 1 và không có bias: một phép tương quan chéo (cross-correlation) giữ nguyên kích thước của bản đồ. `K[1]` có kích thước `(16, 1, 3, 3)`, mười chín kernel còn lại có kích thước `(16, 16, 3, 3)`.
- `a[l]` và `b[l]` có kích thước `(16,)`: sau phép tích chập, mỗi kênh được nhân với một số riêng và cộng thêm một số riêng.
- `W` có kích thước `(16, 10)` và `c` có kích thước `(10,)`.

Tổng cộng là 44 730 số. Không có đường tắt nào đi vòng qua một lớp, và không có lớp chuẩn hoá nào.

## Thử mạng thường trước

Trước hết, hãy dựng đúng mạng này trong PyTorch và huấn luyện nó.

- Các lớp: `nn.Conv2d(c_in, 16, 3, padding=1)` và một ReLU, hai mươi lần, cùng với hai phép gộp (pooling), phép lấy giá trị lớn nhất trên toàn bản đồ (global max) và `nn.Linear(16, 10)`. Theo cách viết của bộ chấm thì `a` bằng 1 và `b` là bias của chính phép tích chập. Giữ nguyên trọng số ban đầu do PyTorch tạo ra.
- Cách huấn luyện: đổi thang giá trị của ảnh như bộ chấm làm, lấy các lô 64 ảnh, dùng `AdamW` với lịch `OneCycleLR` có tốc độ học (learning rate) cao nhất là 0.01, trong 20 epoch. Trên GPU, việc này mất vài giây.

Test mẫu của checkpoint này là một file `.npz` tải về được, có 4000 ảnh huấn luyện và 1000 ảnh kiểm tra kèm nhãn (`_test_images`, `_test_labels`) để bạn đo. Sau đó:

1. Theo dõi hàm mất mát (loss) qua từng epoch.
2. Đưa một lô qua mạng chưa huấn luyện, và sau mỗi lớp in ra đầu ra của nó khác nhau bao nhiêu giữa ảnh này với ảnh khác: `h.std(dim=0).mean()` với đầu ra `h` có kích thước `(64, 16, H, W)`.
3. Bỏ mười bốn trong hai mươi lớp, giữ lại hai lớp trước mỗi phép gộp và hai lớp sau phép gộp cuối, rồi huấn luyện sáu lớp đó.

<!-- page -->

Nếu đã chạy thử, bạn thấy đại khái như sau.

- **Hàm mất mát đứng yên.** Nó cứ ở mức 2.303, tức là $\ln 10$: giá trị mất mát khi mạng trả lời "ký hiệu nào cũng một phần mười" cho mọi ảnh.
- **Các ảnh không còn khác nhau.** Trong mạng chưa huấn luyện, đầu ra của lớp đầu tiên khác nhau trung bình khoảng 0.2 giữa ảnh này với ảnh khác. Sau lớp thứ tư, con số này dưới 0.01, và sau lớp thứ mười chỉ còn 0.00002. Lớp cuối cùng không còn gì để phân loại.
- **Sáu lớp thì học được.** Vẫn những lớp ấy, vẫn cách huấn luyện ấy, mạng đoán đúng từ 98.0% đến 99.6% số ảnh kiểm tra.

Không lớp nào bị hỏng cả. Với trọng số ban đầu của PyTorch, mỗi lớp chỉ truyền tiếp khoảng một phần ba sự khác nhau giữa các ảnh mà nó nhận được. Bốn lần liên tiếp thì không sao; hai mươi lần liên tiếp thì còn $0.35^{20} \approx 10^{-9}$. Ở chiều ngược lại, gradient cũng nhỏ dần như vậy, nên các lớp đầu không nhận được tín hiệu gì và không bao giờ thay đổi. Đổi tốc độ học cũng không chữa được điều đó.

Cái còn thiếu là một thứ đặt lại độ lớn sau mỗi lớp. Lớp của bạn làm đúng việc đó: dù phía trước có gì, một kênh đi ra khỏi nó luôn có trung bình $\beta$ và độ lệch chuẩn $|\gamma|$. Hãy đặt một `nn.BatchNorm2d(16)` vào giữa mỗi phép tích chập và ReLU của nó, không đổi gì khác, rồi huấn luyện lại.

## Nộp bài thế nào

Mạng của bộ chấm không có lớp chuẩn hoá. Nó chỉ có `a[l]` và `b[l]`: sau mỗi phép tích chập, mỗi kênh được nhân một lần và cộng một lần. Như vậy là đủ. Hãy tìm xem `a[l]` và `b[l]` phải là gì, để mạng của bộ chấm tính ra đúng những gì mạng bạn đã huấn luyện tính ra trong `model.eval()`.

## Nhiệm vụ

```python
def solve(train_images: np.ndarray, train_labels: np.ndarray) -> np.ndarray
```

- `train_images` có kích thước `(4000, 28, 28)`, kiểu `uint8`: mỗi ký hiệu 400 ảnh, đã xáo trộn. `train_labels` có kích thước `(4000,)`: số thứ tự lớp của các ảnh, `0..9`.
- Huấn luyện ngay trong `solve` và trả về mạng của bộ chấm dưới dạng một mảng số thực phẳng gồm 44 730 số. Với từng lớp theo thứ tự: `K[l]` trải phẳng lần lượt theo từng hàng (row-major, đúng cách PyTorch lưu, nên cứ lấy `conv.weight` như nó vốn có), rồi `a[l]`, rồi `b[l]`. Sau hai mươi lớp: `W` trải phẳng theo từng hàng, rồi `c`. Tức là

```python
np.concatenate([K[1].ravel(), a[1], b[1], K[2].ravel(), a[2], b[2], ..., K[20].ravel(), a[20], b[20], W.ravel(), c])
```

Bạn dùng được numpy và PyTorch (`torch`, không có torchvision). Máy chấm có một RTX 5060 Ti 16 GB: hãy huấn luyện trên `torch.device("cuda")`.

## Cách chấm

Mỗi test có 1000 ảnh kiểm tra được giấu đi, tạo ra theo cùng một cách với các ảnh huấn luyện. Bộ chấm chạy mạng ở trên với các số của bạn trên những ảnh đó, bằng float64, và một test đạt khi ít nhất **97%** số dự đoán là đúng. Mỗi test, `solve` có **40 giây** theo đồng hồ thực cho mọi việc: chuyển dữ liệu lên GPU, huấn luyện và đóng gói các trọng số. Giới hạn bộ nhớ là 6 GB RAM. Có 3 test, chạy lần lượt trong cùng một tiến trình.

Huấn luyện trên GPU không lặp lại được chính xác: cùng một đoạn code, mỗi lần chạy có thể lệch nhau vài phần mười phần trăm. Hãy chừa cho mình một khoảng dư.

## Ghi chú

- `nn.BatchNorm2d` lưu $\gamma$ trong `.weight`, $\beta$ trong `.bias`, trung bình động và phương sai động trong `.running_mean` và `.running_var`, còn $\varepsilon$ trong `.eps`.
- `nn.Linear(16, 10)` lưu trọng số với kích thước `(10, 16)`. Bộ chấm cần `W` có kích thước `(16, 10)`.
- Phép tích chập đứng trước lớp này không cần bias. Nếu bạn vẫn giữ bias, `b[l]` phải tính đến cả nó.
- **Kiểm tra trước khi nộp.** Tự viết lượt tính xuôi của bộ chấm, chạy nó với mảng phẳng của bạn trên vài trăm ảnh kiểm tra của test mẫu, rồi so các điểm số với điểm số từ `model.eval()`. Chúng phải khớp nhau đến bốn hoặc năm chữ số. Nếu đã khớp mà độ chính xác vẫn thấp, hãy so `model.eval()` với `model.train()` trên cùng những ảnh đó.
- Lời giải mẫu là mạng thường ở trên, thêm hai mươi lớp `nn.BatchNorm2d` và bỏ bias của các phép tích chập. Mỗi test, nó mất từ 4 đến 6 giây khi GPU đang rảnh, và đoán đúng khoảng 99.5% số ảnh kiểm tra (98.9% ở lần kém nhất trong chín lần chạy).
- Bộ chấm chỉ thấy 44 730 số chứ không biết bạn làm ra chúng bằng cách nào, nên còn những cách khác để đạt. Hãy dùng chính lớp bạn đã viết: một nửa điều checkpoint này muốn dạy nằm ở bước đổi sang mạng của bộ chấm.
- Trang kết quả vẽ sự khác nhau còn lại giữa các ảnh sau mỗi lớp trong hai mươi lớp của bạn, và những ảnh kiểm tra mà mạng đoán sai.
