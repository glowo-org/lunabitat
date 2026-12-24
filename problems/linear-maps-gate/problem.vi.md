Một quy trình huấn luyện thay đổi mỗi bức ảnh một chút trước khi mạng nơ-ron nhìn thấy nó: quay ảnh, lật ảnh, hoặc làm ảnh nghiêng sang một bên. Nhờ vậy, mạng học được từ nhiều phiên bản của cùng một bức ảnh. Việc này gọi là **tăng cường dữ liệu** (data augmentation), và mỗi thay đổi như thế là một ma trận.

![Một mảnh ảnh nhỏ đi qua một quy trình hai bước: đầu tiên là một phép lật, sau đó là một phép quay nhỏ.](figure:pipeline)

Đây là **bài kiểm tra cuối khối** (gate) của khối *Matrices as linear maps*, khối thứ hai của lộ trình đại số tuyến tính. Mục tiêu của bài là cho biết bạn đã tự làm việc được với các ma trận của một quy trình như vậy mà không cần trợ giúp hay chưa. Vì thế các câu hỏi không kèm lời giải thích nào. Nếu đã quen xem ma trận như một ánh xạ, bạn có thể bỏ qua các bài luyện tập của khối và bắt đầu ngay từ đây.

Mỗi lượt làm bài cho bạn một quy trình, áp dụng lên một **mảnh ảnh** (patch) nhỏ. Quy trình có hai bước, và mỗi bước là một ánh xạ tuyến tính của mặt phẳng. Lượt sau, bạn nhận một quy trình khác, với những con số khác và những loại bước khác.

Khi câu trả lời của bạn cho một câu hỏi không đạt, câu hỏi đó sẽ nêu tên kỹ năng cần luyện thêm. Hãy làm bài luyện tập của kỹ năng đó, rồi quay lại với một quy trình mới.

Mảnh ảnh nằm trên màn hình: $x$ hướng sang phải và $y$ hướng **xuống**, đúng như cách đếm các hàng điểm ảnh. Gốc toạ độ nằm ở tâm mảnh ảnh, nên không có gì bị tịnh tiến. Điểm được viết bằng toạ độ $(x, y)$, và được viết thành cột khi có ma trận tác động lên nó. Bạn chỉ cần giấy và bút chì: biểu mẫu nhận phân số, căn bậc hai và các biểu thức khác.
