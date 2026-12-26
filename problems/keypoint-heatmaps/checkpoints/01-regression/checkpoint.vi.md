---
title: Mỗi ảnh tám con số
---
Muốn lấy toạ độ từ một mạng nơ-ron, cách trực tiếp nhất là hỏi thẳng nó các toạ độ đó. Trong **hồi quy toạ độ (coordinate regression)**, các lớp tích chập (convolution) biến ảnh thành các bản đồ đặc trưng (feature map), bản đồ đặc trưng cuối cùng được trải phẳng (flatten) thành một vectơ dài, và các lớp tuyến tính (linear layer) biến vectơ đó thành tám số: $x$ và $y$ của bốn góc. Hàm mất mát (loss) so tám số này với tám số thật.

Bộ phân loại trong *From a Linear Classifier to a CNN* gộp bản đồ đặc trưng cuối cùng thành một số cho mỗi đặc trưng, vì câu hỏi là *ký hiệu nào* chứ không phải *ở đâu*. Ở đây cả bản đồ được trải phẳng, nên mỗi ô của nó có trọng số riêng trong lớp tuyến tính theo sau.

## Nhiệm vụ

```python
def solve(train_images: np.ndarray, train_points: np.ndarray, test_images: np.ndarray) -> np.ndarray
```

- `train_images` có kích thước `(1000, 96, 96)`, kiểu `uint8`.
- `train_points` có kích thước `(1000, 4, 2)`, kiểu `float32`: bốn góc của từng ảnh huấn luyện, theo thứ tự trên bên trái, trên bên phải, dưới bên phải, dưới bên trái, mỗi góc là `(x, y)`.
- `test_images` có kích thước `(500, 96, 96)`, kiểu `uint8`, vẽ theo cùng một cách.
- Huấn luyện một mạng ngay trong `solve` và trả về một mảng số thực kích thước `(500, 4, 2)`: các góc của từng ảnh kiểm tra, theo cùng thứ tự, mỗi góc là `(x, y)`.

Có thể dùng numpy và PyTorch (`torch`, không có torchvision). Máy chấm có một RTX 5060 Ti 16 GB: hãy huấn luyện trên `torch.device("cuda")`.

## Cách chấm

Một góc được tính là tìm thấy khi điểm của bạn cách góc thật không quá **6 điểm ảnh**, đo theo đường thẳng. Một test đạt khi tìm thấy ít nhất **85%** trong 2000 góc của nó. `solve` có **90 giây** cho mỗi test, tính theo thời gian thực, cho mọi việc: chuyển dữ liệu lên GPU, huấn luyện và dự đoán. Giới hạn bộ nhớ là 6 GB RAM. Có 3 test, chạy lần lượt trong cùng một tiến trình.

Huấn luyện trên GPU không lặp lại được chính xác: cùng một đoạn mã, mỗi lần chạy cho kết quả chênh nhau vài phần mười phần trăm. Hãy chừa cho mình một khoảng dư.

Tệp `.npz` của test mẫu có cả các góc thật của ảnh kiểm tra, trong `_test_points`, nên bạn có thể đo mạng của mình trước khi nộp.

## Ví dụ

Cách đo, trên một ảnh:

```python
truth = np.array([[20.0, 30.0], [50.0, 28.0], [52.0, 60.0], [18.0, 62.0]])
yours = np.array([[23.0, 34.0], [50.5, 27.0], [59.0, 60.0], [18.0, 62.0]])
np.hypot(*(yours - truth).T)    # [5.0, 1.118, 7.0, 0.0]
```

Ba trong bốn góc được tìm thấy: 7.0 đã vượt quá 6 điểm ảnh.

## Ghi chú

- $x$ là cột và $y$ là hàng, còn numpy lấy điểm ảnh bằng `image[y, x]`. Nếu bạn đổi nhầm thứ tự hai số này, mạng vẫn học bình thường, không báo lỗi gì. Hãy vẽ vài dự đoán lên ảnh trước khi tin vào một con số.
- Hãy chuẩn hoá ảnh trước lớp đầu tiên: trừ trung bình của các điểm ảnh huấn luyện, rồi chia cho độ lệch chuẩn của chúng. Dù bạn huấn luyện với toạ độ ở thang đo nào, kết quả trả về phải tính bằng điểm ảnh.
- Đây là bài toán hồi quy: sau lớp cuối không có hàm kích hoạt (activation), và mất mát là khoảng cách giữa các số. L1, smooth L1 và sai số bình phương đều vượt được ngưỡng này.
- Lời giải mẫu mất khoảng 12 giây cho mỗi test khi GPU rảnh và tìm được khoảng 97% số góc. Ngưỡng cố ý đặt thấp: ở checkpoint này, điều cần làm là có được một quy trình huấn luyện cho các điểm, chạy trọn từ đầu đến cuối.
- Trang kết quả vẽ các sai số của bạn: mỗi góc kiểm tra là một chấm tại ($x$ của bạn − $x$ thật, $y$ của bạn − $y$ thật), cùng hình phóng to các góc của ba ảnh kiểm tra. Hãy xem chúng, kể cả khi đã đạt.
