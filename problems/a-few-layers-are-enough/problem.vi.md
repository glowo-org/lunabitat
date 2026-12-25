Hãy nhìn một mảnh ảnh (patch) chụp tấm vải kẻ sọc dưới ánh đèn. Hàng nào của mảnh ảnh cũng có những sọc giống nhau. Các hàng chỉ khác nhau ở một điều: có bao nhiêu ánh sáng chiếu vào chúng.

![Một mảnh ảnh có ba hàng và bốn cột. Mỗi điểm ảnh là ánh sáng của hàng nhân với sọc của cột chứa nó.](figure:column_times_row)

Lưu một mảnh ảnh như vậy tốn rất ít. Chỉ cần lưu các sọc một lần, thành một hàng, và ánh sáng của từng hàng, thành một cột: 7 con số cho 12 điểm ảnh. Với mảnh ảnh 64×64 điểm ảnh thì đó là 128 con số thay cho 4096. Một bảng số bằng một cột nhân một hàng được gọi là một **lớp (layer)**.

Các trọng số của một [bộ lọc (filter)](concept:cross-correlation) cũng là một bảng số. Khi bảng đó là một lớp, bộ lọc chạy nhanh hơn nhiều.

Khó ở chỗ mảnh ảnh cắt từ một bức ảnh thật không phải là một lớp, và trọng số của nhiều bộ lọc hữu ích cũng vậy. Nhưng bảng số nào cũng là **tổng** của các lớp. Phân tích trị kỳ dị tìm ra các lớp đó, và cho mỗi lớp một độ mạnh, gọi là trị kỳ dị (singular value) của nó. Thường thì vài lớp mạnh đã chứa gần hết cả bảng. Mục tiêu của bài này là cắt một bảng số xuống còn vài lớp mạnh nhất, và biết chính xác cắt như vậy thì mất bao nhiêu.

Bạn cần biết tính tay [phân tích trị kỳ dị (singular value decomposition)](concept:svd) của một ma trận nhỏ, như trong *Turn, Stretch, Turn*, và [các vectơ riêng (eigenvector) của ma trận đối xứng](concept:symmetric-eigen), như trong *Two Stretches at Right Angles*. Bạn gõ các số, vectơ và ma trận vào một biểu mẫu, và mỗi lượt làm bài nhận những con số khác.

Các quy ước sau dùng cho cả bài:

- Vectơ là cột, và $v^\top$ là vectơ $v$ viết thành một hàng. Hàng của bảng được đếm từ trên xuống, cột được đếm từ trái sang, đều bắt đầu từ 1.
- Trong một mảnh ảnh, số càng lớn thì điểm ảnh càng sáng.
- Mọi đáp án đều là số chính xác: gõ phân số như `5/7` và căn bậc hai như `sqrt(29)`.
