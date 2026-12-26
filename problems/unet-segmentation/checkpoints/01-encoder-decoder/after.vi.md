## Mạng biết cái gì, nhưng chỉ biết đại khái ở đâu

Hãy quay lại trang trước, xem những cảnh kiểm tra bạn sai nhiều nhất. Ảnh cuối của mỗi hàng đánh dấu các điểm ảnh sai: màu đỏ nếu chúng nằm dọc theo một đường viền, màu vàng nếu nằm ở chỗ khác. Nếu mạng của bạn giống lời giải mẫu, gần như không có màu vàng. Trong số điểm ảnh sai của lời giải mẫu, **95% nằm dọc theo một đường viền**, tức là chạm vào một ranh giới, trong khi chỉ 8% tổng số điểm ảnh nằm ở đó. Ở đó nó đúng 92%, còn ở mọi chỗ khác nó đúng 99.96%.

Vậy mạng gần như luôn biết mỗi thứ là *cái gì*, còn mỗi thứ nằm *ở đâu* thì nó chỉ biết chính xác tới một hai điểm ảnh.

## Cả hai đều do các phép gộp

Nhờ ba phép gộp (pooling), một ô của bản đồ 8×8 ở nút cổ chai (bottleneck) nhìn thấy trọn ngôi sao, trọn hình vuông. Cũng vì ba phép gộp đó mà một ô ứng với cả một mảng 8×8 điểm ảnh. [Phép gộp lấy giá trị lớn nhất (max pooling)](concept:pooling-and-strides) giữ phản hồi mạnh nhất trong cửa sổ của nó, và quên mất phản hồi đó nằm ở đâu trong cửa sổ.

![Một đặc trưng phản hồi với đường viền (màu trắng), trên hai mảng 8×8 điểm ảnh. Đỉnh nhọn của ngôi sao nằm ở hai chỗ khác nhau, mà sau ba phép gộp chỉ còn lại cùng một con số.](figure:one_cell)

Bộ phân loại muốn đúng như vậy. Mạng phân vùng thì cần lấy lại thông tin *ở đâu*, và decoder phải vẽ lại đường viền đi qua từng mảng từ những con số mô tả mảng đó, ở lời giải mẫu là 256 số mỗi ô. Nó học được cách vẽ đại khái, và làm cùn các góc và các đỉnh nhọn.

IoU trung bình hầu như không bị ảnh hưởng: nó đếm điểm ảnh, mà phần lớn điểm ảnh của những hình này nằm sâu bên trong đường viền. Nhưng không phải thứ gì đáng phân vùng cũng dày như thế.
