**Mô hình phát hiện vật (detector)** là một mạng nhìn vào một bức ảnh và vẽ một hộp quanh mỗi thứ mà nó được huấn luyện để tìm. Mô hình trong bài này tìm chó. Nó cho mỗi hộp một **điểm số (score)** từ 0 đến 1. Điểm số càng cao thì mô hình càng chắc rằng trong hộp có một con chó.

Một mô hình như vậy tốt đến đâu? Muốn biết, bạn cần những bức ảnh mà trong đó có người đã tự tay vẽ một hộp quanh từng con chó. Rồi bạn so các hộp của mô hình với các hộp vẽ tay này.

![Một bức ảnh có hai con chó. Nét đứt: các hộp vẽ tay. Xanh dương: các hộp của một mô hình, đánh số từ điểm số cao nhất trở xuống.](figure:two_dogs)

Việc này trông có vẻ dễ, cho đến khi bạn bắt tay vào làm. Mô hình đã vẽ năm hộp, mà chỉ có hai con chó. Hộp 4 nằm quanh một bụi cây, nên nó sai. Nhưng hộp 1 và hộp 3 đều nằm trên con chó bên trái. Cả hai đều đúng sao? Còn hộp 2 chỉ chứa nửa thân trước của con chó kia. Như thế đã đủ chưa?

Ở đây, hai người có thể trả lời khác nhau. Khi đó họ chấm cùng một mô hình ra hai kết quả, và không ai nói được trong hai mô hình, cái nào tốt hơn. Vì vậy phải có một quy tắc. Với mỗi hộp, quy tắc này quyết định mô hình đã tìm thấy một con chó, hay hộp đó là báo nhầm.

Mục tiêu của bài này là tự tay áp dụng quy tắc đó: nói được mỗi hộp của một mô hình là phát hiện đúng hay báo nhầm. Dù mô hình tìm chó, tìm ô tô hay tìm khối u, những con số cho biết nó tốt đến đâu đều được tính từ quyết định này.

Bạn cần biết trước một điều: [IoU của hai hộp](concept:intersection-over-union). Nó cho biết hai hộp chồng lên nhau nhiều đến đâu, từ 0 (không có phần chung) đến 1 (trùng khít). Mọi IoU đều cho sẵn, nên bạn không phải tính số nào.

Bài này không phải viết code. Bạn đọc một danh sách và đánh dấu các dòng trong đó. Mỗi lượt làm bài nhận một bức ảnh khác.
