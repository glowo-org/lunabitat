Một máy ảnh nhìn một bảng hiệu chuẩn (calibration board) từ phía bên. Trên bảng, các đỉnh của những ô vuông tạo thành một lưới ngay ngắn. Trong ảnh, vẫn những đỉnh đó tạo thành một lưới nghiêng. Mỗi bước dọc theo bảng đưa bạn đi một mũi tên trong ảnh, và mỗi bước ngang qua bảng đưa bạn đi một mũi tên khác.

![Trái: cái bảng, nhìn thẳng từ phía trước. Phải: các đỉnh của nó trong ảnh, với $y$ hướng xuống. Một bước dọc theo bảng là mũi tên xanh lam, và một bước ngang qua bảng là mũi tên cam. Đỉnh xanh lục cách 1 bước dọc và 2 bước ngang, trên bảng cũng như trong ảnh.](figure:two_grids)

Bây giờ một bộ dò (detector) tìm thấy một đỉnh ở một điểm ảnh nào đó. Đó là đỉnh nào của bảng? $x$ và $y$ của điểm ảnh không nói ra điều đó. Bạn cần hai con số khác: bao nhiêu bước xanh lam và bao nhiêu bước cam dẫn tới điểm ảnh đó, tính từ đỉnh được đánh dấu ở giữa bảng. Hai con số ấy là **toạ độ (coordinates)** của điểm ảnh trên lưới của bảng, và hai mũi tên là một **cơ sở (basis)**.

Thị giác máy tính dùng những lưới riêng như vậy suốt. Hiệu chuẩn máy ảnh gán cho mỗi đỉnh dò được vị trí của nó trên bảng. Tư thế của một máy ảnh là ba trục riêng của nó trong không gian. Và ba bức ảnh chụp một vật dưới ba ngọn đèn là đủ để tạo ra ảnh của nó dưới bất kỳ ngọn đèn nào khác, vì ba ngọn đèn cũng là một cơ sở.

Vậy một cơ sở là một bộ các bước do bạn chọn. Bài này hỏi: khi nào một bộ các bước đủ tốt để mỗi điểm có đúng một địa chỉ, và tìm địa chỉ đó thế nào. Nó mở đầu khối về cơ sở và tính trực giao. Từ các bài trước, bạn cần lưới nghiêng của *Mixing Two Colours*, cách đọc ma trận theo cột (*Where the Basis Lands*), phép khử của *Three Matches, One Affine Map*, và không gian null (null space) của *None, One or a Line of Them*.

Mọi thứ đều làm bằng tay: bạn gõ các số và vectơ vào một biểu mẫu, và mỗi lượt làm bài nhận một bộ số khác. Các số là số nguyên hoặc phân số có mẫu nhỏ. Hãy giữ phân số ở dạng phân số, và gõ đúng như vậy: `7/3`, không phải 2.33.

Vectơ được viết thành cột. Một điểm ảnh là $(x, y)$ với $x$ hướng sang phải và $y$ hướng xuống, như trong một bức ảnh, và các trang vẽ ảnh theo cách đó. Bút chì và giấy kẻ ô vuông là đủ.
