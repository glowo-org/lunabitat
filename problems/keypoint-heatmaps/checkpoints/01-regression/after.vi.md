## Mỗi vị trí một trọng số

Hãy quay lại trang trước và nhìn hình vẽ các sai số của bạn: các chấm tụ thành một đám tròn, rộng vài điểm ảnh. Mạng biết mỗi góc nằm ở khoảng nào, và chỉ biết đến thế. Lời giải mẫu tìm được 97% số góc trong phạm vi 6 điểm ảnh, với sai số trung vị là 2.1 điểm ảnh. Thứ khiến nó không chính xác được hơn là lớp ngay sau bước trải phẳng (flatten).

Phép tích chập (convolution) dùng cùng những trọng số ở mọi vị trí, nên những gì nó học được từ một tấm thẻ vẫn đúng với tấm thẻ nằm ở bất cứ đâu. Dời tấm thẻ sang phải 8 điểm ảnh, và bản đồ đặc trưng (feature map) cuối cùng của lời giải mẫu hiện ra đúng hoạ tiết đó, lệch sang phải một ô.

Lớp tuyến tính (linear layer) thì ngược lại: nó có một trọng số riêng cho từng đặc trưng ở từng ô. Nó phải học xem "đặc trưng này, ở ô (3, 7)" ứng với bao nhiêu điểm ảnh, rồi học lại điều đó cho ô (3, 8) từ những ảnh khác, vì trong lớp này không có gì gắn hai ô với nhau. Ở lời giải mẫu, lớp này có 4.7 triệu trọng số, mà chỉ có 1000 ảnh để học.

## Nửa bức ảnh

Một thí nghiệm cho thấy điều đó. Chỉ huấn luyện lời giải mẫu trên những ảnh có tấm thẻ nằm ở nửa trái, khoảng 500 ảnh. Rồi kiểm tra nó với các tấm thẻ ở từng nửa:

- thẻ ở bên trái: sai số trung vị 2.8 điểm ảnh;
- thẻ ở bên phải: sai số trung vị 25 điểm ảnh.

![Bản đồ đặc trưng cuối cùng, 12×12 ô. Xanh dương: những ô từng có góc trên bên trái của một tấm thẻ huấn luyện trong thí nghiệm này. Ở hình bên phải, góc đó rơi vào một ô (cam) mà lớp tuyến tính chưa từng thấy góc nào.](figure:half_a_picture)

Ở bên phải, mạng hoàn toàn mất phương hướng: nếu ảnh nào cũng trả lời bằng cùng một tấm thẻ trung bình thì sai số cũng chỉ là 23 điểm ảnh. Các lớp tích chập phản hồi với một góc ở đó y như ở bên trái, nhưng lớp tuyến tính chưa bao giờ được biết một phản hồi ở phía ấy ứng với toạ độ nào.

Sáu điểm ảnh là một ngưỡng dễ. Checkpoint tiếp theo vẫn hỏi những góc đó, và khắt khe hơn nhiều.
