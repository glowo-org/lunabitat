---
title: Một lớp và một hộp
---
Mỗi ảnh ở checkpoint này có đúng **một** ký hiệu. Vì vậy câu trả lời cho một ảnh là năm con số: lớp của ký hiệu và bốn cạnh của hộp. Hãy huấn luyện một mạng cho ra năm số đó.

Bạn đã từng xây cả hai nửa của nó. Trong *From a Linear Classifier to a CNN*, lớp được đọc ra từ một phép gộp trên toàn bản đồ (global pooling), phép gộp này cố ý bỏ đi thông tin *ở đâu*. Ở bước đầu của *Locating Keypoints with a CNN*, toạ độ được đọc ra từ một bản đồ đặc trưng (feature map) trải phẳng và các lớp tuyến tính (linear layer). Một mạng có thể kết thúc theo cả hai cách: chung các lớp tích chập (convolution), rồi tách thành hai đầu ra (head), một đầu gộp và một đầu trải phẳng, với hàm mất mát (loss) là tổng của mất mát phân loại và mất mát hồi quy.

## Nhiệm vụ

```python
def solve(train_images: np.ndarray, train_boxes: np.ndarray, train_classes: np.ndarray, test_images: np.ndarray) -> np.ndarray
```

- `train_images` có kích thước `(1000, 96, 96)`, kiểu `uint8`: mỗi ảnh một ký hiệu.
- `train_boxes` có kích thước `(1000, 4)`, kiểu `float32`: hộp `[x1, y1, x2, y2]` của ký hiệu trong từng ảnh huấn luyện.
- `train_classes` có kích thước `(1000,)`: số thứ tự lớp của ký hiệu đó, `0..4`.
- `test_images` có kích thước `(400, 96, 96)`, kiểu `uint8`, vẽ theo cùng một cách.
- Huấn luyện một mạng ngay trong `solve` và trả về một mảng số thực kích thước `(400, 5)`: mỗi ảnh kiểm tra một hàng `[class, x1, y1, x2, y2]`.

Có thể dùng numpy và PyTorch (`torch`, không có torchvision). Máy chấm có một RTX 5060 Ti 16 GB: hãy huấn luyện trên `torch.device("cuda")`.

## Cách chấm

Một ảnh kiểm tra được tính là **đúng** khi lớp của bạn là lớp thật và hộp của bạn có IoU ít nhất **0.5** với hộp thật. Một test đạt khi đúng ít nhất **60%** trong 400 ảnh của nó.

`solve` có **60 giây** cho mỗi test, tính theo thời gian thực, cho mọi việc: chuyển dữ liệu lên GPU, huấn luyện và dự đoán. Giới hạn bộ nhớ là 6 GB RAM. Có 2 test, chạy lần lượt trong cùng một tiến trình.

Huấn luyện trên GPU không lặp lại được chính xác: cùng một đoạn mã, mỗi lần chạy cho kết quả chênh nhau vài phần trăm. Hãy chừa cho mình một khoảng dư.

Tệp `.npz` của test mẫu có cả đáp án của các ảnh kiểm tra, trong `_test_boxes` và `_test_classes`, nên bạn có thể đo mạng của mình trước khi nộp.

## Ví dụ

```python
truth = np.array([20.0, 30.0, 44.0, 50.0])    # 24 wide, 20 high: area 480
yours = np.array([23.0, 32.0, 47.0, 54.0])    # 24 wide, 22 high: area 528
```

Hai hộp có phần chung $21 \cdot 18 = 378$ và cùng nhau phủ $480 + 528 - 378 = 630$, nên IoU là $378 / 630 = 0.6$. Nếu lớp cũng đúng thì ảnh này được tính là đúng.

## Ghi chú

- `x` là cột và `y` là hàng, còn numpy lấy điểm ảnh bằng `image[y, x]`. Nếu bạn đổi nhầm thứ tự hai số này, mạng vẫn học bình thường, không báo lỗi gì, rồi trả về mọi hộp bị lật qua đường chéo của ảnh.
- Hãy chuẩn hoá ảnh trước lớp đầu tiên. Hãy cho mạng học những con số có độ lớn ngang với đầu ra lúc mới bắt đầu, chẳng hạn hộp tính theo tỉ lệ so với cạnh ảnh, rồi đổi về điểm ảnh khi trả về.
- Hai mất mát có thang đo khác nhau. Với hộp tính theo tỉ lệ, mất mát của hộp chỉ là vài phần trăm trong khi mất mát của lớp vẫn còn trên 1: hãy tăng trọng số cho nó, nếu không hộp sẽ được học sau cùng và kém nhất.
- Lớp tuyến tính nhận bản đồ lớn hay nhỏ là điều quan trọng. Trải phẳng ở 12×12, lời giải mẫu đúng khoảng một nửa số ảnh kiểm tra. Thêm một phép gộp trước khi trải phẳng, tức là ở 6×6, nó chỉ còn một phần tư số trọng số phải học từ cùng 1000 ảnh, và đúng khoảng ba phần tư.
- Ngưỡng cố ý đặt thấp. Lời giải mẫu mất khoảng 7 giây cho mỗi test.
- Trang kết quả vẽ các hộp của bạn lên ảnh kiểm tra, ảnh tệ nhất trước. Hãy xem chúng, kể cả khi đã đạt.
