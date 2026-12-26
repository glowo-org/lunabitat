## Chỉ phần cuối thay đổi

Mạng của bạn tìm được ít nhất 85% số góc trong phạm vi nửa điểm ảnh, còn mạng ở checkpoint 1 thì 25 góc mới được một. Để biết khác biệt đến từ đâu, hãy lấy lời giải mẫu của checkpoint 1 và giữ nguyên năm lớp tích chập (convolution). Thay bước trải phẳng (flatten) và các lớp tuyến tính (linear layer) bằng một phép tích chập 1×1, bốn heatmap 12×12 và một soft-argmax, rồi huấn luyện y như cũ:

- với các lớp tuyến tính: sai số trung vị 2.1 điểm ảnh, 4% số góc trong phạm vi nửa điểm ảnh;
- với heatmap và soft-argmax: sai số trung vị 0.38 điểm ảnh, 66% trong phạm vi nửa điểm ảnh.

Các lớp tuyến tính phải học xem mỗi ô ứng với bao nhiêu điểm ảnh. Soft-argmax không phải học gì về vị trí: vị trí của một ô chính là chỉ số của nó, $i$ và $j$ trong công thức.

## Tấm thẻ dời đi, câu trả lời dời theo

Sau checkpoint 1, bạn đã thấy mạng hồi quy được huấn luyện với các tấm thẻ ở nửa trái của ảnh: sai 2.8 điểm ảnh ở bên trái, 25 ở bên phải. Vẫn thí nghiệm đó, với lời giải mẫu của checkpoint này, huấn luyện không có các bản lật gương để nó không bao giờ thấy tấm thẻ nào ở bên phải:

- thẻ ở bên trái: sai số trung vị 0.27 điểm ảnh;
- thẻ ở bên phải: sai số trung vị 0.27 điểm ảnh.

Không trọng số nào trong mạng này thuộc về một vị trí. Dời tấm thẻ thì heatmap dời theo (chính xác khi dời một số nguyên ô của bản đồ thô nhất, gần như chính xác với mọi khoảng dời khác), và soft-argmax cũng vậy. Đó là tính **đẳng biến (equivariance)** với phép tịnh tiến, được giữ từ lớp đầu tiên cho tới câu trả lời.

![Một ví dụ nhỏ, không phải mạng đã huấn luyện. Tấm thẻ dời sang phải ba ô, heatmap $p$ của góc trên bên trái dời theo, và điểm trung bình (xanh lá) cũng thế.](figure:map_moves)

## Giữa hai ô

Trong hình, góc nằm ở một phần ba quãng đường từ ô này sang ô kế tiếp, và hai ô chia nhau trọng số theo tỉ lệ hai một. Điểm trung bình cho biết điều đó, còn chỉ riêng ô lớn nhất thì không.

Ô càng mịn thì điểm trung bình càng chính xác. Với heatmap 48×48 của lời giải mẫu thay cho 12×12, vẫn không có các bản lật gương, 90% số góc nằm trong phạm vi nửa điểm ảnh thay vì 66%. Đưa lời giải mẫu thêm một bước nữa, tới heatmap mịn bằng ảnh, rồi đọc cùng những bản đồ đó theo hai cách:

- với soft-argmax: 95% số góc trong phạm vi nửa điểm ảnh;
- với argmax cứng (hard argmax): 62%.

Điểm trung bình có một điểm yếu: nếu trong ảnh có hai tấm thẻ, nó sẽ nằm ở giữa hai tấm, nơi chẳng có gì. Vì thế, các mạng phải tìm nhiều vật thể đọc các đỉnh của bản đồ.

Các mạng tìm khớp của cơ thể thường kết thúc bằng $K$ bản đồ thay vì $2K$ con số. Giờ bạn đã biết làm vậy được gì: một câu trả lời nằm ngay tại nơi có bằng chứng, và chỉ cần học một lần cho mọi vị trí.
