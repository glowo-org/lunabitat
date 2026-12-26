## Một bộ dò cho mọi vị trí

Bộ phân loại tuyến tính có 2304 trọng số cho mỗi lớp, mỗi trọng số gắn với một điểm ảnh. Những gì nó học được về một đầu mũi tên ở góc trên bên trái không giúp gì khi đầu mũi tên nằm ở chỗ khác. Thêm các lớp ẩn (hidden layer) ngay trên điểm ảnh cũng vô ích: trọng số của chúng vẫn gắn với từng điểm ảnh, và ở bài này một mạng như thế vẫn chỉ đúng một phần mười.

Một phép tích chập (convolution) 3×3 có 9 trọng số cho mỗi cặp kênh vào và kênh ra, và dùng đúng 9 trọng số đó ở mọi vị trí. Một nét chỉ cần xuất hiện một lần, ở bất cứ đâu, là bộ dò tốt lên ở mọi nơi. Dịch ảnh đi, và bản đồ đặc trưng (feature map) dịch theo: đó là tính **đẳng biến (equivariance)** với phép tịnh tiến.

![Cùng ba trọng số (trắng là 1, tối là 0), gắn với ba điểm ảnh, hoặc trượt trên ảnh như một kernel. Khi đầu mũi tên dời chỗ, điểm số của các trọng số gắn cố định giảm về 0, còn giá trị lớn nhất của bản đồ đặc trưng vẫn là 3.](figure:tied_or_shared)

## Phép gộp quên đi vị trí

Bản đồ đặc trưng vẫn cho biết mỗi hoạ tiết nằm *ở đâu*, trong khi câu hỏi chỉ là *ký hiệu nào*. Nếu trải phẳng bản đồ đặc trưng cuối cùng rồi đưa vào một lớp tuyến tính, mỗi trọng số của lớp đó lại gắn với một vị trí. Mạng của lời giải mẫu với phần cuối như vậy, huấn luyện không có tăng cường dữ liệu (data augmentation), chỉ đúng khoảng 30% số ảnh kiểm tra. Thay phần đó bằng phép gộp lấy giá trị lớn nhất trên toàn bản đồ (global max pooling), nó đúng hơn 80% một chút.

Phép gộp giữ lại phản hồi mạnh nhất của mỗi đặc trưng và cố ý bỏ đi thông tin *ở đâu*: đó là tính **bất biến (invariance)** với phép tịnh tiến. Phần sau nó lại chính là checkpoint 1, mỗi lớp một tổng có trọng số và một bias, nhưng giờ tính trên câu trả lời cho những câu hỏi như "trong ảnh này có đầu mũi tên ở đâu đó không?" Khi đáp án là một khung bao (box) hay một mặt nạ (mask) thay vì một lớp, *ở đâu* lại chính là điều phải giữ.

## Phần đóng góp của việc huấn luyện

Kiến trúc quyết định mạng có thể học được gì từ 250 ảnh, còn cách huấn luyện quyết định nó có học được hay không. Lời giải mẫu cần hai thứ:

- **Dịch ngẫu nhiên** mỗi lô (batch). Không có việc này, mạng học thuộc lòng: đúng 100% trên ảnh huấn luyện, thấp hơn nhiều trên ảnh kiểm tra. Dịch ảnh không làm thay đổi ký hiệu trong ảnh, nên ta có thêm ảnh mới mà không tốn gì, và chỉ riêng điều đó đưa lời giải mẫu từ hơn 80% một chút lên 99%. Mạng vốn đã xử lý mọi vị trí như nhau. Điều thay đổi khi dịch là cách ảnh rơi vào lưới của các phép gộp 2×2, không lần nào giống lần nào.
- **Độ lớn ổn định**: đầu vào được chuẩn hoá (trừ trung bình của các điểm ảnh huấn luyện, rồi chia cho độ lệch chuẩn của chúng), và [chuẩn hoá theo lô (batch normalisation)](concept:batch-normalization) làm điều tương tự cho từng kênh sau mỗi phép tích chập. Bỏ các lớp chuẩn hoá đi, lời giải mẫu chỉ đạt khoảng 96%, phần lớn các lần chạy đều dưới ngưỡng.
