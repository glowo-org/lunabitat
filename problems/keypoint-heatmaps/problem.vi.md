Bộ phân loại trả lời trong ảnh có *cái gì*. Rất nhiều việc trong thị giác máy tính lại hỏi *ở đâu*: các khớp của cơ thể, các điểm đặc trưng trên khuôn mặt, bốn góc của trang giấy mà ứng dụng quét tài liệu cần nắn phẳng. Những điểm như vậy gọi là **điểm mốc (keypoint)**.

Mỗi ảnh ở đây là ảnh xám 96×96, chụp một **tấm thẻ** trên mặt bàn: một tứ giác sáng, bên trong có vài dòng "chữ" tối. Tấm thẻ được nhìn hơi nghiêng nên các cạnh đối không hẳn song song, nó bị xoay tối đa 25° về một trong hai phía, và nằm ở bất cứ đâu, luôn trọn trong ảnh. Trong ảnh còn nhiều thứ gây nhiễu: nét thừa trên mặt bàn và trên tấm thẻ, những hình tròn mờ, mặt bàn có vân, ánh sáng không đều, độ mờ của ống kính và nhiễu cảm biến.

Mục tiêu là biết cách hỏi một mạng nơ-ron *ở đâu*. Tấm thẻ có thể nằm ở bất cứ chỗ nào, và một góc hiếm khi rơi đúng tâm một điểm ảnh, nên câu trả lời phải đúng ở mọi vị trí và chính xác hơn một điểm ảnh.

Các điểm mốc là bốn **góc** của tấm thẻ:

- Một góc là một điểm $(x, y)$: $x$ chạy theo cột và $y$ chạy theo hàng, tính bằng điểm ảnh. Tâm của điểm ảnh trên cùng bên trái là $(0, 0)$.
- Các góc theo thứ tự **trên bên trái, trên bên phải, dưới bên phải, dưới bên trái**. Tấm thẻ không bao giờ xoay quá 25°, nên góc trên bên trái của nó cũng là góc mà bạn nhìn thấy ở phía trên bên trái trong ảnh.
- Mọi góc đều cách mép ảnh ít nhất 3 điểm ảnh, và không nét thừa nào đến gần một góc hơn 3 điểm ảnh.

![Trái: một tấm thẻ và các góc theo đúng thứ tự. Phải: các điểm ảnh quanh góc 1, mỗi chấm đen là tâm của một điểm ảnh. Góc nằm giữa các chấm.](figure:card)

Bạn huấn luyện mạng bằng PyTorch ngay trong `solve`, trên GPU và trong một khoảng thời gian giới hạn, với 1000 ảnh đã biết các góc, rồi trả về các góc của 500 ảnh mà mạng chưa từng thấy.

Một góc được tính là tìm thấy khi điểm của bạn cách góc thật không quá $r$ điểm ảnh, và một test đạt khi đủ nhiều góc trong 2000 góc của nó được tìm thấy. Các bài báo gọi cách đo này là **PCK**, tỉ lệ phần trăm điểm mốc đúng (percentage of correct keypoints). Mỗi checkpoint cho biết $r$ và tỉ lệ cần đạt.

Trong *Find the Document Corners*, bạn đã tìm những góc như thế bằng các quy tắc tự đặt ra. Bộ chấm chỉ xem các điểm, nên ở đây quy tắc tự đặt ra cũng được chấm như vậy; nhưng điều đáng học nằm ở mạng nơ-ron.
