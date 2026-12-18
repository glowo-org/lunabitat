*A Grid of Your Own* có một lối tắt không dùng được. Bạn cần toạ độ của một điểm trên một lưới nghiêng, và rất dễ muốn lấy tích vô hướng (dot product) của điểm đó với từng vectơ cơ sở. Các con số ra sai, và bạn phải giải một hệ phương trình.

![Cùng một điểm $q = 2\,u_1 + u_2$ trên hai cặp mũi tên có độ dài 1. Các đường nét đứt được hạ từ $q$ vuông góc xuống hai hướng, và mỗi con số cho biết đường nét đứt của nó rơi xuống cách gốc bao xa dọc theo mũi tên: con số đó là tích vô hướng của $q$ với mũi tên. Trái: các tích vô hướng là 2.6 và 2.2, không phải 2 và 1. Phải: chúng đúng bằng 2 và 1.](figure:dots_hit_or_miss)

Hãy nhìn hình bên phải. Hai mũi tên của nó có độ dài 1, và chúng vuông góc với nhau. Trên một cặp như vậy, lối tắt dùng được: toạ độ của $q$ là $q \cdot u_1$ và $q \cdot u_2$, không cần giải gì cả. Một cơ sở như thế gọi là **trực chuẩn (orthonormal)**.

Đặt các vectơ của một cơ sở trực chuẩn vào các cột của một ma trận. Khi đó, để tìm toạ độ trong cơ sở ấy, bạn lấy tích vô hướng với các cột, và đó chính là phép nhân với **ma trận chuyển vị (transpose)** của ma trận đó. Trong *Same Map, Other Axes*, bạn phải tính $P^{-1}$ rồi mới đổi được toạ độ. Với những ma trận này, nghịch đảo đã có sẵn: đó là ma trận chuyển vị.

Mọi phép quay (rotation) đều là một ma trận như vậy. Vì thế bài này chủ yếu nói về máy ảnh. *Pinhole Camera Projection* đưa một điểm của thế giới vào toạ độ của một máy ảnh bằng một phép quay và một phép tịnh tiến (translation):

$$
X_{\text{cam}} = R\,X_{\text{world}} + t
$$

Công thức đó dẫn vào trong máy ảnh. Sớm hay muộn bạn cũng cần đường đi ngược ra, và với một phép quay thì đường ngược ấy không tốn gì cả.

Cơ sở trực chuẩn cũng xuất hiện ở những chỗ xa máy ảnh, chẳng hạn trong nén ảnh.

Bạn cần ma trận chuyển vị và tích $A^\top A$ (*Points as Rows*), tích có hướng (cross product) (*Normals, Areas and Lines Through Points*), tích của hai ma trận cùng với thứ tự của nó (*Order of Composition*), và toạ độ trong một cơ sở (*A Grid of Your Own*). Bạn làm bằng tay: bạn gõ các số, vectơ và ma trận vào một biểu mẫu, và mỗi lượt làm bài nhận một bộ số khác.

Ba quy ước dùng cho cả bài. Vectơ được viết thành cột, và một ma trận tác động lên vectơ ở bên phải nó. Một máy ảnh có các trục của OpenCV: $x$ hướng sang phải, $y$ hướng xuống và $z$ hướng ra phía trước, theo hướng máy ảnh nhìn. Đáp án là số nguyên, số thập phân ngắn và phân số nhỏ; gõ một phân số như `2/7` và một căn bậc hai như `sqrt(7)`.
