Một bộ so khớp (matcher) so một mảnh ảnh (patch) của bức ảnh này với một mảnh ảnh của bức ảnh khác. Trước hết, nó bỏ khỏi mỗi mảnh ảnh những gì không nên tính đến. Cách quen thuộc nhất là trừ đi trung bình, để hai mảnh ảnh chỉ khác nhau ở độ sáng chung vẫn được coi là giống nhau. *Template Matching by ZNCC* bắt đầu như vậy.

Bước đó là một phép khớp (fit). Trong *The Line Nobody Is On*, trung bình là con số gần với tất cả các điểm ảnh nhất, và phép trừ giữ lại phần dư (leftover). Quầng sáng của một ngọn đèn ở bên cạnh cũng khớp được rồi bỏ đi được theo cách đó. Nhưng một bộ so khớp có hàng nghìn mảnh ảnh. Có phải khớp lại từ đầu cho từng mảnh một không?

![Một phép khớp với hai cột $a_1$ và $a_2$, vẽ trong không gian. Các tổ hợp của chúng lấp đầy mặt phẳng màu xám. Các phép đo $b$ nằm ngoài mặt phẳng đó. $p$ là điểm của mặt phẳng gần $b$ nhất, và $e$ là phần dư.](figure:reach)

Hãy xem các giá trị khớp (fitted values) có thể nằm ở đâu. Chúng là $A\,w$, một tổ hợp các cột của $A$, nên dù các ẩn $w$ là gì, chúng vẫn nằm trong mặt phẳng của các cột. Phép khớp chỉ **với tới** được mặt phẳng đó, không hơn. Các phép đo $b$ thì hầu như không bao giờ nằm trong mặt phẳng ấy, nên bình phương tối thiểu lấy điểm gần nhất: hình chiếu $p$ của $b$ lên mặt phẳng, giống như cái bóng của $b$ in xuống đó.

Mục tiêu của bài này là tìm hình chiếu đó bằng một ma trận duy nhất, dùng chung cho mọi $b$:

$$
p = P\,b
$$

$P$ chỉ được tạo từ các cột. Vì vậy bạn có nó trước khi đo bất cứ thứ gì, và chỉ cần nhìn vào nó là biết phép khớp sẽ làm gì.

Bạn cần biết [bình phương tối thiểu (least squares) và hệ phương trình chuẩn (normal equations)](concept:least-squares), như trong *The Line Nobody Is On*; [hình chiếu lên một hướng](concept:vector-projection), như trong *Along the Line and Away from It*; [nghịch đảo của một ma trận $2 \times 2$](concept:matrix-inverse), như trong *Undoing a Warp*; và [Gram–Schmidt cùng thừa số tam giác của nó](concept:gram-schmidt), như trong *Six Numbers, One Rotation*.

Một **mảnh ảnh** ở đây là ba điểm ảnh liền nhau trên một hàng, viết thành một vectơ với điểm ảnh bên trái ở trên cùng, nên bạn vẽ được nó thành một mũi tên trong không gian. **Phần dư** là giá trị đo được trừ đi giá trị khớp, theo đúng thứ tự đó. Vectơ là cột.

Bạn làm bằng bút chì và giấy rồi gõ đáp án vào một biểu mẫu, và mỗi lượt làm bài nhận những con số khác. Mọi đáp án đều là số nguyên hoặc phân số. Phân số thì cứ gõ nguyên dạng, chẳng hạn `-5/16`; gõ một tổng như `1/3 + 1/14` cũng được.
