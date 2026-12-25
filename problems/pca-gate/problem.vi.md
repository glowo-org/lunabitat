Một bộ theo dõi (tracker) phải tìm lại cùng một vật trong mỗi khung hình mới của video: một quả bóng, một món đồ chơi, một miếng đánh dấu trên robot. Manh mối đơn giản nhất của nó là màu của vật. Ở khung hình đầu tiên, có người đánh dấu vật, và bộ theo dõi lấy vài điểm ảnh của vật làm **mẫu (sample)**.

Các mẫu không có cùng một màu. Ánh sáng, bóng tối và chính bề mặt của vật làm màu thay đổi một chút từ điểm ảnh này sang điểm ảnh khác. Vậy các mẫu là một đám điểm nhỏ, gọi là **cụm màu (colour cluster)** của vật. Với mỗi điểm ảnh của một khung hình mới, bộ theo dõi hỏi: màu này có thuộc về cụm không?

![Các mẫu màu của một vật (chấm tròn) và ba điểm ảnh của một khung hình mới (hình vuông), mỗi điểm được vẽ bằng màu của chính nó.](figure:cluster)

Đây là **bài kiểm tra cuối khối** (gate) của khối *Covariance and principal components*, khối thứ tám và cũng là khối cuối cùng của lộ trình đại số tuyến tính. Mục tiêu của bài là cho biết bạn đã tự gói được một cụm như vậy vào vài con số, và tự làm việc được với chúng, mà không cần trợ giúp hay chưa. Vì thế các câu hỏi không kèm lời giải thích nào. Nếu đã biết ma trận hiệp phương sai và các thành phần chính rồi, bạn có thể bỏ qua các bài luyện tập của khối và bắt đầu ngay từ đây.

Mỗi lượt làm bài cho bạn một cụm, và lượt sau bạn nhận một cụm khác. Khi câu trả lời của bạn cho một câu hỏi không đạt, câu hỏi đó sẽ nêu tên kỹ năng cần luyện thêm. Hãy làm bài luyện tập của kỹ năng đó, rồi quay lại với một cụm mới.

## Quy ước

- Màu của một điểm ảnh được cho bằng **sắc độ (chroma)** của nó: một điểm $(a, b)$, là phần còn lại của màu khi bỏ độ sáng đi. Số $a$ tăng khi đi từ xanh lá sang đỏ, và $b$ tăng khi đi từ xanh dương sang vàng. Điểm ảnh xám có sắc độ $(0, 0)$. Trong các hình, $a$ hướng sang phải và $b$ hướng lên trên.
- Trong bảng mẫu, mỗi hàng là một mẫu. Vectơ là cột, trong câu thì viết là $(a, b)$.
- Mọi trung bình, mọi phương sai và mọi hiệp phương sai đều chia cho $N$, số mẫu, không bao giờ chia cho $N - 1$.
- **Vectơ đơn vị (unit vector)** có độ dài 1.

Bạn chỉ cần giấy và bút chì. Biểu mẫu nhận phân số, căn bậc hai và các biểu thức khác, chẳng hạn `47/5` hoặc `3/sqrt(34)`.
