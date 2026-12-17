Hai khung hình của một video cho thấy cùng một cảnh, cách nhau một chút thời gian. Một bộ so khớp (matcher) tìm ra vài điểm xuất hiện trong cả hai. Ba cặp điểm khớp như vậy là đủ để tính ra một **phép biến dạng affine** (affine warp): ánh xạ đưa mọi điểm của một ảnh, ảnh nguồn (source), tới vị trí của nó trong ảnh kia, ảnh đầu ra (output). Chống rung video, căn chỉnh ảnh (image registration) và tăng cường dữ liệu (data augmentation) dùng những phép biến dạng như vậy, hoặc những họ hàng gần của chúng.

![Một phép biến dạng ví dụ. Bên trái: một ảnh nguồn có ba điểm được so khớp. Bên phải: ảnh đầu ra, nơi các điểm đó rơi vào (màu xanh lá). Đường thẳng vẫn thẳng, và các đường song song vẫn song song.](figure:overview)

Bài này là **bài kiểm tra cuối khối** (gate) của khối *Linear systems, inverses and determinants*, khối thứ ba của lộ trình đại số tuyến tính. Bốn bài luyện tập của khối có nhiệm vụ dạy. Bài kiểm tra thì không dạy, nó chỉ kiểm tra. Kết quả của nó cho bạn và cho lộ trình (roadmap) biết bạn đã nắm khối này đủ vững hay chưa. Nếu bạn đã biết phép khử, định thức, ma trận nghịch đảo và không gian null, hãy bỏ qua phần luyện tập và vào thẳng đây.

Mỗi lượt làm bài cho bạn một phép biến dạng, được tính từ ba cặp điểm khớp, rồi hỏi bạn về nó những câu cần đến điều mà khối này dạy. Không có lời giải thích nào trên đường đi. Mỗi câu hỏi nói rõ nó hỏi gì và câu trả lời theo quy ước nào, và bạn gõ các con số, vectơ và ma trận vào một biểu mẫu. Mỗi lượt làm bài nhận một phép biến dạng khác, và một câu hỏi có thể được hỏi theo cách khác.

Khi câu trả lời của bạn cho một câu hỏi không đạt, câu hỏi đó nêu tên kỹ năng cần luyện. Hãy làm bài luyện tập cho kỹ năng đó, rồi quay lại lấy một phép biến dạng mới.

Một điểm được viết bằng toạ độ $(x, y)$, tính từ tâm của ảnh chứa nó, và được viết thành cột khi một ma trận tác động lên nó. Chỉ cần bút chì và giấy: mọi đáp án là số nguyên hoặc phân số có mẫu nhỏ.
