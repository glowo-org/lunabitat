Một quy trình tăng cường dữ liệu (augmentation pipeline) kéo giãn một bức ảnh, rồi xoay nó. Một phép biến dạng ảnh (warp) xoay ảnh quanh tâm của nó, chứ không quanh góc ảnh. Một bộ theo dõi (tracker) biết thế giới trông thế nào trong mắt camera 1, và camera 1 trông thế nào trong mắt camera 2. Nó muốn biết thế giới trông thế nào trong mắt camera 2. Mỗi việc này là vài ánh xạ nối tiếp nhau, và bạn viết mỗi việc thành một **tích** (product) của các ma trận.

![Chữ F với một phép kéo giãn và một phép quay, theo hai thứ tự. Hình vuông nét đứt là chỗ ban đầu; mũi tên xanh dương và mũi tên cam là nơi $e_1$ và $e_2$ (các mũi tên đơn vị dọc theo $x$ và $y$) rơi tới.](figure:two_orders)

Hãy nhìn hai kết quả. Hai bước như nhau; chỉ thứ tự của chúng khác, và hai hình không khớp nhau. Tích của các ma trận cũng có thứ tự, và lỗi nằm chính ở đó. Đổi chỗ hai thừa số thì code vẫn chạy, kích thước vẫn khớp, và những con số sai trông cũng ổn như những con số đúng.

*Points as Rows* đã định nghĩa tích của hai ma trận và nói trong một dòng rằng bạn không được đổi chỗ các thừa số của nó. Bài này nói về dòng đó. Bạn cần các ma trận của *Rotation, Scale, Shear, Mirror*, quy tắc $(AB)x = A(Bx)$ của *Points as Rows*, và cách viết điểm ảnh $(x, y)$ thành $(x, y, 1)$, từ *Normals, Areas and Lines Through Points*. Bạn làm bằng tay: bạn gõ các ma trận và các điểm vào một biểu mẫu, và mỗi lượt làm bài nhận những con số khác.

Có hai quy ước dùng ở mọi nơi. Vectơ là vectơ cột, và ma trận tác động lên vectơ đứng bên phải nó. Và mỗi phép quay đều được cho dưới dạng một ma trận, với đủ các phần tử: bạn không bao giờ phải tìm một góc hay chiều của một phép quay. Hãy đọc kỹ ở mỗi trang thứ tự tác động của các ánh xạ, vì thứ tự đó đổi từ trang này sang trang khác và từ lượt làm này sang lượt làm khác.

Bút chì và giấy là đủ. Phần lớn đáp số là số nguyên; số còn lại là phân số có mẫu là 5.
