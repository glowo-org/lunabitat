Mở mã nguồn của gần như bất kỳ mạng thị giác nào trong mười năm qua, bạn sẽ thấy giữa mỗi phép tích chập (convolution) và ReLU của nó còn một dòng nữa: một lớp chuẩn hoá (normalisation layer). Bỏ những dòng đó đi, một mạng sâu có thể chẳng học được gì.

**Chuẩn hoá theo lô (batch normalisation)** xét lần lượt từng kênh (channel) của các bản đồ đặc trưng (feature map) trong một lô (batch) ảnh. Nó trừ đi trung bình của kênh tính trên cả lô rồi chia cho [độ lệch chuẩn](concept:variance), nên kênh đi ra có trung bình 0 và phương sai 1. Sau đó nó nhân với hệ số $\gamma$ (scale) và cộng độ dịch $\beta$ (shift): mỗi kênh có hai số này, được học như mọi trọng số khác.

![Các bản đồ đặc trưng của một lô bốn ảnh. Mọi số của một kênh, trong tất cả các ảnh, dùng chung một trung bình và một độ lệch chuẩn.](figure:one_channel)

Vì vậy, kết quả lớp này cho ra với một ảnh còn phụ thuộc vào các ảnh khác trong lô. Mục tiêu của bài này là hiểu mạng được gì từ điều đó, và phải trả giá gì: mạng sâu đến đâu thì mỗi kênh vẫn giữ được độ lớn của nó, nhưng huấn luyện xong, lớp này phải làm việc mà không có lô nào.

Một phần của bài bạn viết tay bằng numpy, một phần là huấn luyện bằng PyTorch trên GPU của máy chấm, trong một khoảng thời gian giới hạn.
