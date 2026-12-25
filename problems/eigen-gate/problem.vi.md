Một bộ theo dõi (tracker) bám theo một **mảnh ảnh (patch)** nhỏ qua các khung hình của một video. Nó cần biết hai điều về mảnh ảnh đó. Từ khung hình này sang khung hình kế tiếp, hình ảnh bên trong mảnh ảnh bị biến dạng, và bộ theo dõi phải biết nó biến dạng thế nào. Bộ theo dõi còn phải tìm lại được mảnh ảnh, và chỉ làm được điều đó khi độ sáng bên trong thay đổi đủ nhiều từ điểm ảnh này sang điểm ảnh khác.

![Một mảnh ảnh trong ba khung hình. Hình vuông nét đứt là mảnh ảnh ở khung hình 0. Từ mỗi khung hình sang khung hình kế tiếp, nó đi qua cùng một phép biến dạng.](figure:followed)

Bộ theo dõi lưu mỗi điều đó thành một ma trận có hai hàng và hai cột: một **phép biến dạng (warp)** cho sự thay đổi hình dạng, và một ma trận thứ hai được tạo từ độ sáng của mảnh ảnh. Nhìn vào bốn con số của một ma trận như vậy thì chưa thấy được nó làm gì. Các trị riêng (eigenvalue) và vectơ riêng (eigenvector) của nó thì cho thấy điều đó.

Đây là **bài kiểm tra cuối khối** (gate) của khối *Eigenvalues and eigenvectors*, khối thứ sáu của lộ trình đại số tuyến tính. Mục tiêu của bài là cho biết bạn đã tự tìm được trị riêng và vectơ riêng, và tự làm việc được với chúng, mà không cần trợ giúp hay chưa. Vì thế các câu hỏi không kèm lời giải thích nào. Nếu đã biết trị riêng rồi, bạn có thể bỏ qua các bài luyện tập của khối và bắt đầu ngay từ đây.

Mỗi lượt làm bài cho bạn một mảnh ảnh, và lượt sau bạn nhận một mảnh ảnh khác. Khi câu trả lời của bạn cho một câu hỏi không đạt, câu hỏi đó sẽ nêu tên kỹ năng cần luyện thêm. Hãy làm bài luyện tập của kỹ năng đó, rồi quay lại với một mảnh ảnh mới.

## Quy ước

- Mũi tên và điểm trên mảnh ảnh được đo từ tâm của nó, tính bằng điểm ảnh: $x$ hướng sang phải và $y$ hướng **xuống**, như trong ảnh. Vectơ là cột, và ma trận tác động lên vectơ đứng bên phải nó.
- Phép biến dạng $W$ biến mũi tên $x$ của một khung hình thành mũi tên $Wx$ của khung hình kế tiếp. Chừng nào máy ảnh còn chuyển động theo cùng một kiểu, phép biến dạng giữa hai khung hình liền nhau vẫn là một. Các phép biến dạng ở đây mạnh hơn trong thực tế nhiều, để các con số được nhỏ.
- Các trị riêng của một ma trận được đánh số từ số lớn nhất: $\lambda_1 > \lambda_2$.
- **Vectơ đơn vị (unit vector)** có độ dài 1.

Bạn chỉ cần giấy và bút chì. Biểu mẫu nhận phân số, căn bậc hai và các biểu thức khác, chẳng hạn `7/3` hoặc `5/sqrt(41)`.
