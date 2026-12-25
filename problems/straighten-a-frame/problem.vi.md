Một mạng nơ-ron nhìn ảnh chụp một cái cốc và phải cho biết cái cốc đang xoay thế nào. Câu trả lời là một phép quay (rotation): một ma trận có ba cột, cột nào cũng dài 1 và vuông góc với hai cột kia.

Mạng không thể cho bạn ngay một ma trận như thế. Lớp cuối của nó chỉ đưa ra những con số bình thường. Sau khi huấn luyện, chín con số có thể tới rất gần một phép quay, nhưng không bao giờ đúng hẳn, mà một ma trận chỉ gần đúng thì vừa quay vừa kéo giãn vật.

Vì vậy người ta chỉ đòi hỏi ở mạng ít hơn: sáu con số bất kỳ. Hãy xem chúng là hai mũi tên trong không gian, $a_1$ và $a_2$. Từ hai mũi tên đó, một quy trình cố định dựng nên một phép quay chính xác, miễn là chúng không nằm trên cùng một đường thẳng. Ngày nay nhiều mạng ước lượng tư thế (pose network) cho ra phép quay theo cách này.

![Trái: hai mũi tên mà mạng cho ra. Phải: ba cột của phép quay mà quy trình dựng từ chúng. Hai mũi tên nhạt vẫn là $a_1$ và $a_2$.](figure:six_numbers)

Đó là **quy trình Gram–Schmidt (Gram–Schmidt process)**, có từ rất lâu trước mạng nơ-ron. Trong bài này bạn tự tay thực hiện nó. Mục tiêu là biến những mũi tên dài ngắn tuỳ ý, lệch nhau một góc tuỳ ý, thành những mũi tên dài 1 vuông góc với nhau, và biết quy trình giữ lại gì, bỏ đi gì ở những mũi tên bạn đưa vào.

Bạn cần biết [hình chiếu của một vectơ lên một hướng](concept:vector-projection) và phần còn lại của vectơ đó, [tích có hướng (cross product)](concept:cross-product) (*Normals, Areas and Lines Through Points*), và [các cột trực chuẩn (orthonormal)](concept:orthogonal-matrices) với phép thử $Q^\top Q = I$ (*The Transpose Leads Back*).

Bạn gõ các vectơ và ma trận vào một biểu mẫu, và mỗi lượt làm bài nhận những con số khác. Mọi đáp số đều là số nguyên hoặc phân số nhỏ. Phân số thì gõ nguyên dạng: `5/11`, không phải 0.4545.

Vectơ là vectơ cột, và $\lVert v \rVert$ là độ dài của $v$.
