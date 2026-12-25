Bộ phân loại trả lời trong ảnh có *cái gì*. **Mô hình phát hiện vật (detector)** còn trả lời *ở đâu*: nó vẽ một hộp quanh mỗi vật tìm được và gọi tên vật đó. Máy ảnh cần một hộp như thế để lấy nét vào khuôn mặt, ô tô cần nó để phanh khi có người đi bộ. Nhưng một ảnh có thể có một vật, nhiều vật, hoặc không có vật nào, còn đầu ra của một mạng nơ-ron thì lúc nào cũng có cùng kích thước.

Mục tiêu của bài này là hiểu làm sao một mạng như thế vẫn trả lời được cho bao nhiêu vật cũng được: mọi vị trí trong ảnh đều nhận cùng một câu hỏi nhỏ, *ở đây có vật nào không?*, và mỗi vị trí chỉ trả lời cho chính nó.

Ảnh ở đây là ảnh xám 96×96. Trong ảnh có các **ký hiệu (glyph)**, là những nét sáng trên nền tối hơn, thuộc năm loại: lớp `0` là dấu cộng, `1` là dấu nhân, `2` là vòng tròn, `3` là hình vuông và `4` là hình tam giác.

Mỗi ký hiệu rộng từ 10 đến 42 điểm ảnh, và cao cũng trong khoảng đó. Nó bị xoay tối đa 12° về một trong hai phía, chiều rộng và chiều cao được co giãn riêng, mỗi chiều tối đa một phần tư, còn bề rộng nét và độ sáng thì thay đổi. Xung quanh có nét nhiễu (clutter): 4 đến 9 nét thừa, mỗi nét dài 3 đến 9 điểm ảnh, đôi khi đè lên ký hiệu. Ánh sáng không đều, và có nhiễu cảm biến.

Bạn huấn luyện mạng bằng PyTorch ngay trong `solve`, trên GPU và trong một khoảng thời gian giới hạn, và mạng được chấm trên những ảnh nó chưa từng thấy. Mỗi checkpoint cho biết cách đo và ngưỡng cần đạt.

## Hộp

**Hộp (box)** của một ký hiệu là hình chữ nhật thẳng đứng nhỏ nhất bao quanh nét vẽ của nó, viết là `[x1, y1, x2, y2]`: cạnh trái, cạnh trên, cạnh phải và cạnh dưới.

- `x` chạy theo cột và `y` chạy theo hàng, tính bằng điểm ảnh, và cả hai đều là số thực: `[17.3, 40.9, 38.0, 66.2]` là một hộp.
- Góc trên bên trái của ảnh là `(0, 0)` và góc dưới bên phải là `(96, 96)`. Điểm ảnh `image[r, c]` là hình vuông từ `(c, r)` đến `(c + 1, r + 1)`.
- Mọi hộp đều cách mép ảnh ít nhất một điểm ảnh.

Hai hộp được so với nhau bằng [IoU](concept:intersection-over-union): diện tích phần chung, chia cho diện tích mà cả hai hộp cùng phủ.
