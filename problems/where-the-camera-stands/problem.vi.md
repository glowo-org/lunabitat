Trên lưới nghiêng của *A Grid of Your Own*, bạn phải giải một hệ phương trình mới tìm được toạ độ của một điểm. Có một lối tắt rất dễ nghĩ tới: lấy tích vô hướng (dot product) của điểm đó với từng mũi tên của lưới. Nhưng trên một lưới nghiêng, lối tắt này cho ra những con số sai.

![Điểm $q = 2\,u_1 + u_2$ trên hai cặp mũi tên có độ dài 1. Mỗi con số là tích vô hướng của $q$ với một mũi tên. Trái: 2.6 và 2.2, không phải 2 và 1. Phải: đúng bằng 2 và 1.](figure:dots_hit_or_miss)

Ở hình bên phải, lối tắt cho kết quả đúng, không phải giải gì cả. Hai mũi tên ở đó có độ dài 1 và vuông góc với nhau. Một cơ sở (basis) như vậy gọi là **trực chuẩn (orthonormal)**.

Các trục của một máy ảnh cũng là một cơ sở như vậy. *Pinhole Camera Projection* đưa một điểm của thế giới vào toạ độ của máy ảnh bằng một phép quay (rotation) và một phép tịnh tiến (translation):

$$
X_{\text{cam}} = R\,X_{\text{world}} + t
$$

Công thức đó dẫn vào máy ảnh, và bạn thường cần cả đường đi ngược trở ra. Với phần lớn ma trận, muốn đi ngược lại thì phải tính ma trận nghịch đảo (inverse). Mục tiêu của bài này là biết với những ma trận nào thì bạn khỏi phải tính, và vì sao: khi các cột là một cơ sở trực chuẩn, ma trận nghịch đảo đã có sẵn. Đó chính là ma trận **chuyển vị (transpose)**. Mọi phép quay đều là một ma trận như vậy, và việc nén ảnh cũng dùng đến một ma trận như vậy.

Bạn cần biết [phép chuyển vị](concept:matrix-transpose) và tích $A^\top A$, như trong *Points as Rows*; [tích của hai ma trận](concept:matrix-multiplication) và thứ tự của nó, như trong *Order of Composition*; [tích có hướng (cross product)](concept:cross-product), như trong *Normals, Areas and Lines Through Points*; và [toạ độ trong một cơ sở](concept:basis-and-dimension), như trong *A Grid of Your Own*. Bạn làm bằng tay: bạn gõ số, vectơ và ma trận vào một biểu mẫu, và mỗi lượt làm bài nhận những con số khác.

Vectơ là cột, và ma trận tác động lên vectơ đứng bên phải nó. Máy ảnh có các trục như trong OpenCV: $x$ hướng sang phải, $y$ hướng xuống và $z$ hướng ra phía trước, theo hướng máy ảnh nhìn. Đáp án là số nguyên, số thập phân ngắn và phân số nhỏ; gõ phân số như `2/7` và căn bậc hai như `sqrt(7)`.
