Thị giác máy tính hiếm khi chỉ dùng một ánh xạ. Một quy trình tăng cường dữ liệu (augmentation pipeline) kéo giãn một bức ảnh, rồi quay nó. Một bộ theo dõi (tracker) đi từ thế giới tới camera 1, rồi từ camera 1 tới camera 2. Một **tích** (product) của các ma trận làm công việc của cả chuỗi như vậy, và bài này nói về thứ tự các thừa số của nó.

![Chữ F với một phép kéo giãn và một phép quay, theo hai thứ tự. Hình vuông nét đứt là chỗ ban đầu; mũi tên xanh dương và mũi tên cam là nơi $e_1$ và $e_2$ (các mũi tên đơn vị dọc theo $x$ và $y$) rơi tới.](figure:two_orders)

Hai bước như nhau; chỉ thứ tự của chúng khác, và hai hình không khớp nhau. Lỗi hay nằm chính ở đó: đổi chỗ hai thừa số thì code vẫn chạy, kích thước vẫn khớp, và những con số sai trông cũng ổn như những con số đúng.

Bạn cần các [ma trận của phép quay và phép kéo giãn](concept:plane-transformations), như trong *Rotation, Scale, Shear, Mirror*, và quy tắc $(AB)x = A(Bx)$ của *Points as Rows*. Bạn làm bài bằng bút chì và giấy: bạn gõ các ma trận và các điểm vào một biểu mẫu, và mỗi lượt làm bài nhận những con số khác. Phần lớn đáp số là số nguyên; số còn lại là phân số có mẫu là 5.

Vectơ là vectơ cột, và ma trận tác động lên vectơ đứng bên phải nó. Mỗi phép quay đều được cho dưới dạng một ma trận, với đủ các phần tử: bạn không bao giờ phải tìm một góc hay chiều của một phép quay. Hãy đọc kỹ ở mỗi trang thứ tự tác động của các ánh xạ: nó đổi từ trang này sang trang khác và từ lượt làm này sang lượt làm khác.
