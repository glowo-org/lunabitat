Một máy ảnh nhìn từ xa, từ một bên, vào một bảng hiệu chuẩn (calibration board). Trên bảng, các đỉnh của những ô vuông tạo thành một lưới ngay ngắn. Trong ảnh, vẫn những đỉnh đó tạo thành một lưới nghiêng. Mỗi bước dọc theo bảng đưa bạn đi một mũi tên trong ảnh, và mỗi bước ngang qua bảng đưa bạn đi một mũi tên khác.

![Trái: cái bảng, nhìn thẳng từ phía trước. Phải: các đỉnh của nó trong ảnh, với $y$ hướng xuống. Đỉnh xanh lá cách đỉnh được đánh dấu 1 bước xanh dương và 2 bước cam, trên bảng cũng như trong ảnh.](figure:two_grids)

Bây giờ một bộ dò (detector) tìm thấy một đỉnh ở một điểm ảnh nào đó. Đó là đỉnh nào của bảng? Nhìn $x$ và $y$ của điểm ảnh thì không biết được. Bạn cần một địa chỉ khác: từ đỉnh được đánh dấu, phải đi bao nhiêu bước xanh dương và bao nhiêu bước cam để tới điểm ảnh đó. Hai con số ấy là **toạ độ (coordinates)** của điểm ảnh trên lưới của bảng, và hai mũi tên là một **cơ sở (basis)**.

Vậy cơ sở là một bộ các bước do bạn chọn. Mục tiêu của bài này là biết khi nào một bộ các bước cho mỗi điểm đúng một địa chỉ, và cách tìm ra địa chỉ đó. Thị giác máy tính luôn tự chọn các bước cho mình: các ô của một tấm bảng, các trục của một máy ảnh, thậm chí là ba bức ảnh chụp cùng một vật.

Bạn cần biết [tổ hợp tuyến tính (linear combination)](concept:linear-combinations) và lưới nghiêng của nó, như trong *Mixing Two Colours*, [ma trận nhân vectơ](concept:matrix-vector-product), đọc theo cột, như trong *Where the Basis Lands*, và [phép khử (elimination)](concept:gaussian-elimination), như trong *Three Matches, One Affine Map*.

Bạn làm bằng tay, và mỗi lượt làm bài nhận một bộ số khác. Đáp số là số nguyên hoặc phân số có mẫu nhỏ. Phân số thì cứ gõ nguyên dạng: `7/3`, không phải 2.33.

Vectơ là cột, nhưng trong câu văn chúng được viết như điểm, $(x, y)$. Một điểm ảnh là $(x, y)$ với $x$ hướng sang phải và $y$ hướng xuống, như trong một bức ảnh.
