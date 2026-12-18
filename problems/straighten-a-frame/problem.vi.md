Một mạng nơ-ron nhìn ảnh chụp một cái cốc và phải nói cái cốc đang xoay thế nào. Câu trả lời là một phép quay (rotation): một ma trận có ba cột, mỗi cột dài 1, mỗi cột vuông góc với hai cột kia. *The Transpose Leads Back* đã kiểm tra những ma trận như vậy bằng $Q^\top Q = I$.

Một mạng không thể cho bạn trực tiếp một ma trận như thế. Lớp cuối của nó chỉ đưa ra các số thông thường, và không có gì buộc chín số thông thường phải qua được phép thử đó. Sau khi huấn luyện, chúng tới gần. Chúng không bao giờ đúng hẳn, và một ma trận chỉ gần là phép quay thì cũng kéo giãn thứ nó xoay.

Vì vậy người ta hỏi mạng ít hơn: sáu con số, sáu số bất kỳ. Hãy đọc chúng thành hai mũi tên trong không gian, $a_1$ và $a_2$. Rồi một công thức cố định tạo ra một phép quay từ chúng.

![Trái: hai mũi tên, như một mạng cho ra. Chúng có độ dài nào đó, và giữa chúng có một góc nào đó. Phải: ba cột của phép quay mà công thức tạo ra từ chúng. Các mũi tên nhạt lại là $a_1$ và $a_2$.](figure:six_numbers)

Hãy nhìn hình bên phải. Cột đầu $q_1$ giữ hướng của $a_1$. Mũi tên thứ hai bị bẻ hướng, cho tới khi nó vuông góc với mũi tên thứ nhất. Cả hai được đưa về độ dài 1. Cột thứ ba không tốn con số nào: nó là một tích có hướng (cross product). Hai mũi tên bất kỳ không nằm trên cùng một đường thẳng đều cho một phép quay theo cách này, và là một phép quay chính xác. Ngày nay nhiều mạng ước lượng tư thế (pose network) cho ra phép quay của chúng như vậy.

Công thức này lâu đời hơn mạng nơ-ron nhiều. Nó được gọi là **quá trình Gram–Schmidt (Gram–Schmidt process)**, và thị giác máy tính cũng dùng nó ở những chỗ khác. Nó đọc ra tư thế của một tấm đánh dấu phẳng (marker) từ phép biến đổi xạ ảnh (homography) của tấm đó. Và những con số nó gặp trên đường đi là một nửa của một phép phân tích ma trận, thứ mà khối về bình phương tối thiểu (least squares) sẽ cần.

Trong bài này bạn chạy công thức đó bằng tay. Bạn cần phần của một vectơ dọc theo một hướng và phần còn lại của nó (*Along the Line and Away from It*), tích có hướng (*Normals, Areas and Lines Through Points*), các cột trực chuẩn (orthonormal) và phép thử $Q^\top Q = I$ (*The Transpose Leads Back*), và cách đọc một tích theo cột (*Where the Basis Lands*).

Bạn gõ các vectơ và ma trận vào một biểu mẫu, và mỗi lượt làm bài nhận một bộ số khác. Một mạng thật cho ra những số như 0.83 và −1.27. Số của bạn là số nguyên, được chọn sao cho mọi đáp số là số nguyên hoặc một phân số nhỏ. Hãy giữ phân số ở dạng phân số, và gõ đúng như vậy: `5/11`, không phải 0.4545.

Vectơ được viết thành cột. $\lVert v \rVert$ là độ dài của $v$. Giấy và bút chì là đủ.
