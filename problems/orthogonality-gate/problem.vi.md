Một hình vuông đen trắng được in trên một tờ giấy, và một máy ảnh nhìn thấy nó. Hình vuông ấy là một **tấm đánh dấu** (fiducial marker): một hoạ tiết dễ tìm thấy trong ảnh, có bốn đỉnh đo được rất chính xác. Nhờ nó, robot tìm được trạm sạc, và thực tế tăng cường (augmented reality) biết vẽ hình đè lên chỗ nào. Muốn vậy, chương trình phải đổi qua đổi lại giữa hai bộ toạ độ: toạ độ của máy ảnh, và toạ độ của riêng tấm đánh dấu, tính từ một đỉnh và đếm dọc theo các cạnh.

![Một tấm đánh dấu ví dụ, với đỉnh $o$ và hai cạnh xuất phát từ đó: cạnh thứ nhất màu xanh dương, cạnh thứ hai màu cam. Trái: khi được in ra. Phải: trong ảnh của một máy ảnh nhìn nó từ xa và hơi chếch.](figure:overview)

Đây là **bài kiểm tra cuối khối** (gate) của khối *Bases, change of basis and orthogonality*, khối thứ tư của lộ trình đại số tuyến tính. Mục tiêu của bài là cho biết bạn đã tự đổi được giữa những bộ toạ độ như thế mà không cần trợ giúp hay chưa. Vì thế các câu hỏi không kèm lời giải thích nào. Nếu đã biết cơ sở (basis) và ma trận trực giao (orthogonal matrix) rồi, bạn có thể bỏ qua các bài luyện tập của khối và bắt đầu ngay từ đây.

Mỗi lượt làm bài cho bạn một tấm đánh dấu đặt trước một máy ảnh. Lượt sau, bạn nhận một tấm đánh dấu khác, và một câu hỏi có thể được hỏi theo cách khác.

Khi câu trả lời của bạn cho một câu hỏi không đạt, câu hỏi đó sẽ nêu tên kỹ năng cần luyện thêm. Hãy làm bài luyện tập của kỹ năng đó, rồi quay lại với một tấm đánh dấu mới.

Có ba quy ước dùng cho cả bài:

- Vectơ là vectơ cột, và ma trận tác động lên vectơ đứng bên phải nó.
- Một điểm ảnh là $(x, y)$ với $x$ hướng sang phải và $y$ hướng xuống. Các hình vẽ ảnh trong bài cũng theo chiều đó.
- Máy ảnh có các trục như trong OpenCV: $x$ hướng sang phải, $y$ hướng xuống và $z$ hướng ra phía trước, theo hướng máy ảnh nhìn.

Bạn chỉ cần giấy và bút chì. Mọi đáp án đều là số nguyên hoặc phân số, và phải chính xác: phân số thì gõ nguyên dạng, ví dụ `5/7`.
