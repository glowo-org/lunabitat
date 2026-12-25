Hầu hết các mô hình thị giác mà bạn sẽ gặp đều dùng tích chập (convolution). Bài này để bạn tự tìm ra lý do, bắt đầu bằng việc xây một mô hình không dùng nó.

Mỗi ảnh có một trong mười **ký hiệu (glyph)**: dấu cộng, dấu nhân, vòng tròn, hình vuông, hình tam giác, hai thanh ngang, hai thanh dọc, mũi tên chỉ lên, mũi tên chỉ sang phải, góc vuông. Chúng là những nét sáng trên nền tối hơn. Kích thước, bề rộng nét, độ sáng và độ tương phản thay đổi theo từng ảnh, ký hiệu bị xoay tối đa 12° về một trong hai phía, ánh sáng không đều, và có nhiễu cảm biến.

Mục tiêu là hiểu tích chập làm thay đổi điều gì: một trọng số học được điều gì đó về một điểm ảnh, hay về một nét vẽ, dù nét đó nằm ở đâu.

Bạn huấn luyện trong một khoảng thời gian giới hạn, và phải đạt một ngưỡng độ chính xác trên những ảnh mô hình chưa từng thấy. Các số thứ tự lớp `0..9` được gán lại cho các ký hiệu trong mỗi test, nên hãy huấn luyện trên chính những ảnh bạn nhận được.
