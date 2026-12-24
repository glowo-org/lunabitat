So khớp trong thị giác máy tính hiếm khi so trực tiếp các điểm ảnh. Trước hết, mỗi thứ cần so khớp (một vùng ảnh nhỏ quanh một điểm đặc trưng, một khuôn mặt, cả một bức ảnh) được biến thành một **bộ mô tả (descriptor)**: một danh sách các con số cho biết nó trông thế nào, với SIFT là 128 số. Những thứ trông giống nhau thì có danh sách số gần giống nhau. Vậy tìm một cặp khớp nghĩa là: trong tất cả các bộ mô tả đã lưu, cái nào *gần nhất* với bộ mô tả mới?

Bộ mô tả là một vectơ, nên bạn vẽ được nó thành một mũi tên. Hãy nhìn bộ mô tả mới $q$, gọi là truy vấn (query), và hai bộ mô tả đã lưu $a$ và $b$ trên mặt phẳng:

![Cùng ba mũi tên, đo theo hai cách.](figure:two_rulers)

Cái nào gần $q$ hơn? Còn tuỳ bạn đo bằng thước nào. Theo **khoảng cách (distance)** giữa hai đầu mũi tên thì là $a$; theo **góc (angle)** giữa hai mũi tên thì là $b$.

Code thị giác máy tính dùng cả hai thước, và trên cùng một dữ liệu, chúng có thể chọn ra hai kết quả khác nhau. Mục tiêu của bài này là hiểu mỗi thước đo cái gì, và vì sao có lúc chúng không thống nhất với nhau. Cả hai đều được tính từ một tổng nhỏ, **tích vô hướng (dot product)**, và bạn sẽ tính nó bằng tay.

Các bộ mô tả của bạn có 3 hoặc 4 phần tử, đều là số nguyên nhỏ; với 128 phần tử, công thức vẫn như vậy. Bạn không phải viết code: bạn gõ các con số vào một biểu mẫu, và mỗi lượt làm bài nhận một bộ số mới.
