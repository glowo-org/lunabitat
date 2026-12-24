Hai khung hình của một video cho thấy cùng một cảnh, cách nhau một chút thời gian. Một bộ so khớp (matcher) tìm ra vài điểm có mặt trong cả hai. Chỉ cần ba cặp điểm khớp như vậy là tính ra được một **phép biến dạng affine** (affine warp): một ánh xạ giữ cho các đường song song vẫn song song, và đưa mọi điểm của một ảnh, ảnh nguồn (source), tới chỗ của nó trong ảnh kia, ảnh đầu ra (output). Chống rung video dùng những phép biến dạng như vậy để giữ cho hình đứng yên.

![Một phép biến dạng làm ví dụ. Trái: ảnh nguồn với ba điểm đã khớp. Phải: ảnh đầu ra, với chỗ ba điểm đó rơi vào (xanh lục).](figure:overview)

Đây là **bài kiểm tra cuối khối** (gate) của khối *Linear systems, inverses and determinants*, khối thứ ba của lộ trình đại số tuyến tính. Mục tiêu của bài là cho biết bạn đã tự làm được phần đại số tuyến tính của một phép biến dạng như vậy mà không cần trợ giúp hay chưa. Vì thế các câu hỏi không kèm lời giải thích nào. Nếu đã biết hệ phương trình tuyến tính rồi, bạn có thể bỏ qua các bài luyện tập của khối và bắt đầu ngay từ đây.

Mỗi lượt làm bài cho bạn một phép biến dạng, tìm được từ ba cặp điểm khớp. Lượt sau, bạn nhận một phép biến dạng khác, và một câu hỏi có thể được hỏi theo cách khác.

Khi câu trả lời của bạn cho một câu hỏi không đạt, câu hỏi đó sẽ nêu tên kỹ năng cần luyện thêm. Hãy làm bài luyện tập của kỹ năng đó, rồi quay lại với một phép biến dạng mới.

Điểm được viết bằng toạ độ $(x, y)$, tính từ tâm của ảnh chứa nó, và được viết thành cột khi có ma trận tác động lên nó. Bạn chỉ cần giấy và bút chì. Mọi đáp án là số nguyên hoặc phân số có mẫu nhỏ, và phải chính xác: phân số thì cứ gõ nguyên dạng, ví dụ `7/3`.
