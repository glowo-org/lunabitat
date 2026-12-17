Một quy trình huấn luyện thay đổi từng bức ảnh một chút trước khi mạng nơ-ron nhìn thấy nó. Nó quay bức ảnh, lật bức ảnh, hoặc làm bức ảnh nghiêng sang một bên, để mạng học từ nhiều phiên bản của cùng một tấm ảnh. Việc này gọi là **tăng cường dữ liệu** (data augmentation). Ở đây quy trình làm việc trên một **mảnh ảnh** (patch) nhỏ, qua hai bước. Mỗi bước là một ánh xạ tuyến tính của mặt phẳng, và gốc toạ độ nằm ở tâm mảnh ảnh, nên không có gì bị tịnh tiến.

![Một mảnh ảnh đi qua một quy trình hai bước: đầu tiên là phép lật, sau đó là một phép quay nhỏ. Gốc toạ độ vẫn ở tâm mảnh ảnh.](figure:pipeline)

Bài này là **bài kiểm tra cuối khối** (gate) của khối *Matrices as linear maps*, khối thứ hai của lộ trình đại số tuyến tính. Bốn bài luyện tập của khối có nhiệm vụ dạy. Bài kiểm tra thì không dạy. Nó kiểm tra xem bạn đã nắm được khối này chưa, rồi báo cho bạn và cho lộ trình (roadmap) biết. Nếu bạn đã biết ma trận như các ánh xạ rồi, hãy bỏ qua phần luyện tập và vào thẳng đây.

Mỗi lượt làm bài cho bạn một quy trình. Sau đó nó hỏi bạn về hai bước của quy trình đó, bằng những gì khối này dạy. Không có lời giải thích nào trên đường đi. Mỗi câu hỏi nói rõ nó hỏi gì và câu trả lời theo quy ước nào, và bạn gõ các con số vào một biểu mẫu. Mỗi lượt làm bài nhận một quy trình khác: số khác, loại bước khác, cách nói khác.

Khi câu trả lời của bạn cho một câu hỏi không đạt, trang sẽ nêu tên kỹ năng cần luyện. Hãy làm bài luyện tập cho kỹ năng đó, rồi quay lại lấy một quy trình mới.

Mảnh ảnh nằm trên một màn hình: $x$ hướng sang phải và $y$ hướng **xuống**, đúng như cách đếm các hàng điểm ảnh (pixel). Một điểm được viết bằng toạ độ $(x, y)$, và viết thành một cột khi có ma trận tác động lên nó. Chỉ cần bút chì và giấy: mọi đáp án đều có giá trị chính xác.
