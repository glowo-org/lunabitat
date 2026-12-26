---
title: Một mạng nơ-ron bằng PyTorch
---
Vẫn mười ký hiệu (glyph) đó, vẽ theo cùng một cách. Có ba điều thay đổi:

- ảnh có kích thước 48×48, và ký hiệu nằm ở **bất cứ đâu** trong ảnh (luôn nằm trọn bên trong);
- có thêm **nét nhiễu (clutter)**: 4 đến 8 nét thừa, mỗi nét dài 3 đến 8 điểm ảnh, rải rác khắp ảnh, đôi khi đè lên ký hiệu;
- chỉ có **250** ảnh huấn luyện, mỗi lớp 25 ảnh.

## Thử những gì bạn đã có

Trước khi viết gì mới, hãy xem những thay đổi này ảnh hưởng thế nào đến bộ phân loại bạn vừa nộp đạt. Tải test mẫu của checkpoint này về: tệp `.npz` có 250 ảnh huấn luyện, 2000 ảnh kiểm tra, và nhãn của các ảnh kiểm tra đó trong `_test_labels`. Huấn luyện nguyên lời giải checkpoint 1 của bạn trên dữ liệu này ($D$ giờ là 2304), rồi:

1. đo độ chính xác hai lần, trên các ảnh đã dùng để huấn luyện và trên các ảnh kiểm tra;
2. vẽ các cột của $W$ thành ảnh 48×48, như trang kết quả đã vẽ cho bạn.

Khi ký hiệu luôn nằm ở giữa, một trọng số có ý nghĩa gì, và bây giờ nó còn có thể có ý nghĩa gì?

<!-- page -->

Nếu đã chạy thí nghiệm, bạn đã thấy: ảnh huấn luyện nào cũng đúng, còn ảnh kiểm tra thì mười ảnh chỉ đúng khoảng một, bằng với đoán bừa. Mỗi trọng số đã học được rằng điểm ảnh của nó từng sáng trong một ảnh huấn luyện nào đó của lớp, nhưng trong ảnh kiểm tra thì ký hiệu lại nằm ở chỗ khác.

Ký hiệu có thể nằm ở hàng trăm vị trí, mà mỗi lớp chỉ có 25 ảnh: quá ít để học riêng từng ký hiệu ở từng vị trí. Bạn cần một mô hình chỉ học **một lần** xem một nét, một góc hay một đầu mũi tên trông thế nào, tìm ra nó dù nó nằm ở đâu, rồi trả lời "ký hiệu nào?" mà không quan tâm đến vị trí.

## Nhiệm vụ

```python
def solve(train_images: np.ndarray, train_labels: np.ndarray, test_images: np.ndarray) -> np.ndarray
```

- `train_images` có kích thước `(250, 48, 48)`, kiểu `uint8`: mỗi lớp 25 ảnh, đã xáo trộn. `train_labels` có kích thước `(250,)`: số thứ tự lớp của các ảnh, `0..9`.
- `test_images` có kích thước `(2000, 48, 48)`, kiểu `uint8`, vẽ theo cùng một cách.
- Huấn luyện một mô hình ngay trong `solve` và trả về một mảng số nguyên kích thước `(2000,)`: lớp của từng ảnh kiểm tra.

Có thể dùng numpy và PyTorch (`torch`, không có torchvision). Máy chấm có một RTX 5060 Ti 16 GB: hãy huấn luyện trên `torch.device("cuda")`.

## Cách chấm

Một test đạt khi đúng ít nhất **97%** trong 2000 ảnh kiểm tra của nó. `solve` có **20 giây** cho mỗi test, tính theo thời gian thực, cho mọi việc: chuyển dữ liệu lên GPU, huấn luyện và dự đoán. Giới hạn bộ nhớ là 6 GB RAM. Có 3 test, chạy lần lượt trong cùng một tiến trình.

Huấn luyện trên GPU không lặp lại được chính xác: cùng một đoạn mã, mỗi lần chạy cho kết quả chênh nhau vài phần mười phần trăm. Hãy chừa cho mình một khoảng dư.

## Ghi chú

- Lời giải mẫu mất một đến hai giây cho mỗi test và đúng khoảng 99%. Hai mươi giây là quá đủ cho một vòng lặp huấn luyện bình thường trên GPU, nhưng không đủ nếu chạy trên CPU, hay nếu dò tìm siêu tham số (hyperparameter) ngay trong `solve`.
- Tích chập (convolution) áp cùng những trọng số ở mọi vị trí, nên đầu ra của nó cho biết mỗi hoạ tiết được tìm thấy *ở đâu*, và dịch chuyển theo khi ảnh dịch chuyển. Ở đâu đó giữa bản đồ đặc trưng (feature map) cuối cùng và mười điểm số, phải bỏ thông tin *ở đâu* đi.
- Hãy đo trên 2000 ảnh kiểm tra có nhãn của test mẫu, rồi so với độ chính xác trên các ảnh dùng để huấn luyện: 100% so với 85% nghĩa là mô hình đang học thuộc lòng các ảnh (**quá khớp, overfitting**), và thêm epoch chỉ làm nó tệ hơn.
- Khi có quá ít ảnh, cách rẻ nhất là tạo thêm ảnh từ những ảnh đang có. Ở đây, những thay đổi nào giữ nguyên lớp của ảnh, và những thay đổi nào thì không? (Xoay một phần tư vòng thì mũi tên chỉ lên thành mũi tên chỉ sang phải.)
- Nếu mạng có phần cuối đúng, ảnh huấn luyện đủ đa dạng mà vẫn dừng ở khoảng 95–96%, hãy xem độ lớn của các giá trị kích hoạt (activation) thay đổi thế nào từ lớp này sang lớp khác và trong lúc huấn luyện. Điều gì giữ cho nó ổn định?
- 250 ảnh 48×48 nằm gọn trên GPU trong một tensor: hãy lấy các lô (batch) bằng cách đánh chỉ số vào tensor đó.
