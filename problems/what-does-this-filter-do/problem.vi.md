Một ứng dụng chụp ảnh có một nút tên là *Enhance*. Bạn bấm nút, và bức ảnh trông nét hơn. Nút đã làm gì với bức ảnh?

![Một bức ảnh trước và sau khi bấm nút. Ở giữa là bộ lọc: chín con số mà ứng dụng không cho xem.](figure:button)

Đằng sau nút là một **bộ lọc (filter)**. Nó tính mỗi điểm ảnh của ảnh mới từ chín điểm ảnh của ảnh cũ: điểm ảnh ở cùng vị trí và tám điểm lân cận. Ở đâu nó cũng làm như nhau, và để làm vậy nó chỉ cần chín con số, gọi là các **trọng số (weight)**. Nhìn hai bức ảnh, bạn thấy các cạnh (edge) đã rõ hơn. Chín con số thì bạn không thấy.

Nhưng nút nhận mọi loại ảnh, không chỉ ảnh chụp. Mục tiêu của bài này là tìm ra chính xác một bộ lọc ẩn làm gì, bằng cách gửi cho nó những ảnh mà bạn chọn riêng cho việc này.

Đây là một câu hỏi có thật với các mạng phóng to ảnh chụp. Chúng học từ các cặp: một ảnh chụp, và chính ảnh đó được thu nhỏ bằng một bộ lọc do ai đó chọn. Một ảnh lấy từ nơi khác thì thường đã được thu nhỏ theo một cách khác, và không ai ghi lại là cách nào. Với những ảnh như vậy, mạng làm kém hơn nhiều. Vì thế người ta tìm cách xác định bộ lọc trước. Ở đó chỉ còn lại bức ảnh cuối cùng, nên việc này khó hơn.

Bạn viết Python với numpy. Hàm của bạn không bao giờ thấy các trọng số. Nó nhận một hàm `act`: bạn đưa cho `act` một ảnh, và `act` trả về những gì bộ lọc tạo ra từ ảnh đó. Bạn chỉ được gọi `act` vài lần. Vì vậy, hãy nghĩ trước xem bạn muốn thấy gì.

Các ảnh đều là ảnh xám, và mỗi ảnh là một mảng numpy có kích thước `(H, W)`. `picture[y, x]` là điểm ảnh ở hàng $y$, tính từ trên xuống, và cột $x$, tính từ trái sang, cả hai đều đếm từ 0. Một điểm ảnh là một số từ 0 (đen) đến 255 (trắng).

Trong *Same-Size 2D Convolution*, bạn được cho các trọng số của một bộ lọc như vậy và áp dụng nó. Ở đây bạn đi theo chiều ngược lại. Nếu bạn chưa quen với bộ lọc, hãy giải bài đó trước.
