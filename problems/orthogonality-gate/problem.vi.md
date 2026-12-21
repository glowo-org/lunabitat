Một hình vuông đen trắng được in trên một tờ giấy, và tờ giấy nằm trên bàn. Một máy ảnh nhìn thấy hình vuông đó có thể tính ra chính máy ảnh đang đứng ở đâu. Hình vuông này là một **tấm đánh dấu chuẩn (fiducial marker)**, trong bài này gọi tắt là **tấm đánh dấu (marker)**: một hoạ tiết được làm ra để dễ tìm thấy trong ảnh, với bốn đỉnh có thể đo được chính xác. Hai loại thường gặp là ArUco và AprilTag. Thực tế tăng cường (augmented reality) vẽ hình lên trên chúng, robot tìm trạm sạc nhờ chúng, và một số bảng hiệu chuẩn (calibration board) được phủ kín bằng chúng.

![Một tấm đánh dấu ví dụ. Trái: tấm đánh dấu khi được in ra, với đỉnh $o$ của nó và hai cạnh bắt đầu ở đó, cạnh thứ nhất màu xanh lam và cạnh thứ hai màu cam. Phải: cùng tấm đánh dấu đó trong ảnh của một máy ảnh nhìn nó từ xa và từ phía bên.](figure:overview)

Bài này là **bài kiểm tra cuối khối** (gate) của khối *Bases, change of basis and orthogonality*, khối thứ tư của lộ trình đại số tuyến tính. Bốn bài luyện tập của khối có nhiệm vụ dạy. Bài kiểm tra thì không dạy, nó chỉ kiểm tra. Kết quả của nó cho bạn và cho lộ trình (roadmap) biết bạn đã nắm khối này đủ vững hay chưa. Nếu bạn đã biết cơ sở, phép đổi cơ sở, ma trận trực giao và quá trình Gram–Schmidt, hãy bỏ qua phần luyện tập và vào thẳng đây.

Mỗi lượt làm bài cho bạn một tấm đánh dấu trước một máy ảnh, rồi hỏi bạn về nó những câu cần đến điều mà khối này dạy. Không có lời giải thích nào trên đường đi. Mỗi câu hỏi nói rõ nó hỏi gì và câu trả lời theo những quy ước nào, và bạn gõ các con số, vectơ và ma trận vào một biểu mẫu. Mỗi lượt làm bài nhận một tấm đánh dấu khác, và một câu hỏi có thể được hỏi theo cách khác.

Khi câu trả lời của bạn cho một câu hỏi không đạt, câu hỏi đó nêu tên kỹ năng cần luyện. Hãy làm bài luyện tập cho kỹ năng đó, rồi quay lại lấy một tấm đánh dấu mới.

Ba quy ước dùng cho cả bài. Vectơ là cột, và một ma trận tác động lên vectơ đứng bên phải nó. Một điểm ảnh là $(x, y)$ với $x$ hướng sang phải và $y$ hướng xuống, và các trang vẽ ảnh theo cách đó. Máy ảnh có các trục của OpenCV: $x$ hướng sang phải, $y$ hướng xuống và $z$ hướng về phía trước, theo hướng máy ảnh nhìn.

Giấy và bút chì là đủ. Mọi đáp án là số nguyên hoặc phân số; phân số thì gõ đúng như nó, ví dụ `5/7`.
