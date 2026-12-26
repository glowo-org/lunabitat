## Ba dòng mã, và những thứ mảnh hiện ra nguyên vẹn

Nếu bạn đã đưa cho decoder các bản đồ của encoder, thì thứ bạn vừa thêm có tên: **kết nối tắt (skip connection)**. Hãy vẽ mạng này, mỗi kích thước bản đồ một hàng, và nó có hình chữ U. Tên của nó trong các bài báo là **U-Net**.

![Lời giải mẫu của checkpoint này. Bỏ ba kết nối tắt (màu tím) đi thì nó là lời giải mẫu của checkpoint 1.](figure:u_net)

Ngoài ra không có gì khác. Huấn luyện trên cùng những cảnh, cùng 60 epoch, khi không có rồi khi có kết nối tắt, lời giải mẫu đạt:

- IoU trung bình 0.846, rồi 0.984;
- với hình tròn 0.959, rồi 0.993, còn với dây 0.687, rồi 0.978;
- dọc theo các đường viền, cứ tám điểm ảnh thì sai một, rồi 170 điểm ảnh mới sai một.

IoU của hình tròn tăng 0.03, còn của dây tăng 0.29. Hãy quay lại trang trước và nhìn điều đó trong chính các mặt nạ (mask) của bạn: dây liền mạch, và ngôi sao có đủ các đỉnh nhọn.

Kết nối tắt không phải là cách duy nhất để vượt ngưỡng này. Với những cảnh nhỏ thế này, một mạng rộng hơn, không có kết nối tắt và chỉ gộp (pooling) hai lần, cũng đạt nếu được huấn luyện đủ lâu; một mạng không gộp lần nào mà nhìn xa nhờ tích chập giãn (dilated convolution) cũng vậy. Nếu bạn đã đi một trong những cách đó, bạn không làm gì sai. Checkpoint tiếp theo nói về cách của lời giải mẫu, và đề bài ở đó nhắc lại những gì bạn cần biết về nó.

Bạn đã thấy kết nối tắt có tác dụng. Tiếp theo, bạn giải thích vì sao.
