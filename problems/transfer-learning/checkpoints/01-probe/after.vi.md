## 128 con số ấy biết những gì

Lớp của bạn có 2580 số, tìm ra từ 100 ảnh, và nó đoán đúng ít nhất 93% số ảnh kiểm tra, tất cả đều là ảnh của những rune mà backbone chưa từng thấy. Mạng bạn huấn luyện từ đầu có số trọng số phải tìm gấp bốn mươi lần. Nó đạt 60% đến 70% với cách huấn luyện đầu tiên, và khoảng 90% với cách tốt nhất tìm được.

Hãy quay lại trang trước và nhìn hai dãy ảnh bên dưới các lỗi của bạn: đó là những ảnh huấn luyện gần nhất với một ảnh kiểm tra.

- **Theo điểm ảnh**, những ảnh gần nhất có nền tương tự và nét vẽ nằm ở gần cùng một chỗ. Đó là rune nào thì không ảnh hưởng gì. Lấy lớp của ảnh gần nhất làm câu trả lời thì đúng 9% số ảnh kiểm tra của test mẫu, trong khi đoán bừa đúng 5%.
- **Theo đặc trưng (feature) của backbone**, những ảnh gần nhất là các hình vẽ của cùng rune đó: to hơn, mảnh hơn, xoay đi, nằm ở chỗ khác trong ảnh. Vẫn cách trả lời ấy, giờ đúng 92%.

![Ba rune của test mẫu, mỗi rune năm ảnh huấn luyện. Mỗi chấm là một ảnh, các số của nó được dồn về hai trục: những ảnh giống nhau thì nằm gần nhau.](figure:close_together)

Vậy backbone đã làm xong phần khó, kể cả với những rune không nằm trong 200 rune của nó. Để phân biệt 200 rune ấy, nó đã phải học xem mọi rune được tạo nên từ những gì, và những gì không bao giờ quan trọng: rune nằm ở đâu, nét phấn dày bao nhiêu, nét nào là nét thừa. Hai mươi rune của bạn cũng được tạo nên từ chính những thứ đó.

Vì thế chỉ cần một lớp tuyến tính, và mỗi rune chỉ cần năm ảnh. Thứ bạn mượn là kết quả huấn luyện, không phải kiến trúc: cũng mạng ấy nhưng với trọng số PyTorch tạo ngẫu nhiên, một lớp tuyến tính trên 128 đặc trưng của nó chỉ đạt 10% đến 14%.

Những phương pháp học từ ảnh không có nhãn, chẳng hạn DINO (2021), được so sánh với nhau bằng đúng việc bạn vừa làm: đóng băng mạng, huấn luyện một lớp tuyến tính trên các đặc trưng, rồi báo cáo độ chính xác của lớp đó.

## Tiếp theo

Bộ dò tuyến tính (linear probe) tin backbone hoàn toàn: điều gì các đặc trưng không thể hiện thì không lớp tuyến tính nào lấy lại được. Ở đây tin như vậy là an toàn, vì các rune mới được vẽ bằng đúng loại phấn của các rune cũ. Hai mươi rune tiếp theo thì không.
