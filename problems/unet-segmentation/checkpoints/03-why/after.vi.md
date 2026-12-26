## Thông tin *ở đâu* không hề đi qua nút cổ chai

Lời giải thích của bạn đã đạt. Đây là lời giải thích của bài này. Chỗ nào của bạn khác, hãy tìm xem bên nào đúng.

Khối cuối cùng của decoder, ở 64×64, có hai đầu vào:

- **Bản đồ vừa tăng kích thước (upsample)** đã đi qua nút cổ chai (bottleneck), nơi mỗi giá trị nhìn thấy trọn cả hình. Vì thế nó biết *cái gì*: quanh đây có một ngôi sao, đâu đó trong mảng này có một sợi dây. Nó bị nhoè, vì mọi giá trị của nó đều đến từ những ô 8×8 điểm ảnh.
- **Bản đồ đầu tiên của encoder** chưa qua phép gộp (pooling) nào, nên nó biết *ở đâu*: có một cạnh (edge) đi qua đúng điểm ảnh này. Cạnh đó là của cái gì thì nó không biết: mỗi giá trị của nó mới chỉ nhìn thấy một cửa sổ 5×5.

![Hình phác 24×24 điểm ảnh, có một sợi dây (xanh lơ) và đỉnh nhọn của một ngôi sao (hồng). Trái: có cái gì, theo từng ô 8×8. Giữa: các cạnh nằm ở đâu, không có tên. Phải: mặt nạ (mask).](figure:two_maps)

Không bản đồ nào tự làm được việc này. Bạn đã thấy các sợi dây khi không có kết nối tắt (skip connection). Còn bốn phép tích chập (convolution) mà không gộp lần nào thì chỉ được 0.59 trên các cảnh của checkpoint 1: ở giữa một hình tròn, chúng chỉ thấy một mảng xám phẳng. Đặt cạnh nhau, hai bản đồ để lại cho khối này một câu hỏi dễ: cạnh này, chính xác tới từng điểm ảnh, là của ngôi sao mà bản đồ thô nói là đang ở đây. Kết nối tắt không làm decoder vẽ lại chi tiết giỏi hơn. Nó giúp decoder khỏi phải vẽ lại.

## Kết nối tắt phải mịn đến đâu

Giữ một kết nối tắt, bỏ hai cái kia, rồi huấn luyện lại. IoU trung bình là 0.984 khi có cả ba và 0.846 khi không có cái nào:

- chỉ có kết nối 64×64: 0.982, tốt ngang cả ba;
- chỉ có kết nối 16×16: 0.929. Mỗi ô của nó là 4×4 điểm ảnh, mà một sợi dây còn mảnh hơn thế.

Decoder chỉ vẽ được mịn bằng bản đồ mịn nhất mà nó nhận được.

## Vì sao không gộp ít đi

Khi không có kết nối tắt, mỗi phép gộp là một sự đánh đổi. Từ ba phép gộp xuống còn một, IoU của dây tăng từ 0.69 lên 0.89, còn của hình vuông giảm từ 0.95 xuống 0.86: giờ một ô nhìn thấy quá ít của một hình để phân biệt hình vuông với hình tròn. Mạng gộp hai lần có thể đạt checkpoint 2, với lượng tính toán gấp bốn đến năm lần mạng có kết nối tắt, nhưng chỉ vì các hình ở đây rộng nhiều nhất khoảng 30 điểm ảnh. Trong ảnh chụp, mọi thứ rộng tới hàng trăm điểm ảnh, và không còn mức nào dung hoà được cả hai. Kết nối tắt cho phép mạng gộp bao nhiêu lần tuỳ theo *cái gì* đòi hỏi, mà vẫn vẽ chính xác tới từng điểm ảnh.

U-Net ra đời chính là để làm việc đó (Ronneberger, Fischer và Brox, 2015): trong ảnh hiển vi, đường ranh giữa hai tế bào chạm nhau chỉ rộng vài điểm ảnh, và nó là toàn bộ nhiệm vụ.

Trong ResNet, "skip connection" có nghĩa khác: nó nhảy qua hai hay ba lớp rồi được cộng trở lại, nhờ đó những mạng rất sâu mới huấn luyện được. Khi một bài báo vẽ một mũi tên như thế, hãy hỏi nó mang theo điều gì.
