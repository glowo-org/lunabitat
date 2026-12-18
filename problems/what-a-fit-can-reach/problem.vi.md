Một bộ so khớp (matcher) so một mảnh ảnh (patch) của ảnh này với một mảnh ảnh của ảnh khác. Trước khi so, nó bỏ khỏi mỗi mảnh ảnh những gì không nên tính đến. Bước quen thuộc nhất là trừ đi độ sáng trung bình của mảnh ảnh, để một mảnh ảnh chỉ sáng hơn một cách đồng đều vẫn khớp được. Bài *Template Matching by ZNCC* bắt đầu như vậy.

Trừ trung bình trông như một phép tính số học đơn thuần. Nhưng nó cũng là một phép khớp (fit). Trong bài *The Line Nobody Is On*, trung bình là con số gần tất cả các điểm ảnh nhất, phép khớp bình phương tối thiểu (least squares) đơn giản nhất. Phép trừ giữ lại phần dư (leftover) của phép khớp đó.

Bài đó nhìn phép khớp từ phía các ẩn: một độ lợi, một hệ số góc, một tung độ gốc. Bài này nhìn cùng phép khớp ấy từ phía bên kia. Tạm quên các ẩn đi, và hỏi xem các **giá trị khớp** (fitted values) có thể nằm ở đâu.

![Một phép khớp với hai cột, vẽ trong không gian. Mọi tổ hợp của hai cột $a_1$ và $a_2$ đều nằm trong mặt phẳng màu xám. Vectơ đo được $b$ thì không. Phép khớp chỉ với tới được mặt phẳng, nên nó lấy điểm $p$ của mặt phẳng gần $b$ nhất. Phần dư $e$ rời mặt phẳng theo một góc vuông.](figure:reach)

Hãy nhìn hình. Các giá trị khớp là $A\,w$, một tổ hợp của các cột của $A$. Dù các ẩn $w$ là gì, một tổ hợp như vậy vẫn nằm trong mặt phẳng của các cột. Mặt phẳng đó là tất cả những gì phép khớp với tới được. Các phép đo $b$ hầu như không bao giờ nằm trong nó, vì có nhiễu. Vì vậy bình phương tối thiểu lấy điểm của mặt phẳng gần $b$ nhất: nó hạ một đường vuông góc từ $b$ xuống mặt phẳng.

Hạ một đường vuông góc là một **phép chiếu** (projection), và một ma trận làm được việc đó:

$$
p = P\,b
$$

Trong bài này bạn dựng ma trận đó và dùng nó. Bạn sẽ thấy $P$ chỉ được tạo từ các cột. Nó phụ thuộc vào chỗ bạn đo, chứ không phụ thuộc vào giá trị bạn đo được. Chỉ một điều đó thôi mà giải thích được về các phép khớp nhiều hơn bạn tưởng.

Bạn cần phép khớp một ẩn và hệ phương trình chuẩn (normal equations) của bài *The Line Nobody Is On*, phép chiếu lên một hướng của bài *Along the Line and Away from It*, nghịch đảo (inverse) của một ma trận $2 \times 2$ của bài *Undoing a Warp*, và quá trình Gram–Schmidt cùng nhân tử tam giác của nó trong bài *Six Numbers, One Rotation*.

Các quy ước sau dùng cho cả bài:

- Một **mảnh ảnh** là ba điểm ảnh nằm liền nhau trên một hàng. Nó được viết thành một vectơ có ba thành phần, điểm ảnh bên trái ở trên cùng, nên có thể vẽ nó thành một mũi tên trong không gian.
- Độ sáng được đo từ một màu xám ở giữa. Một số dương là sáng hơn màu xám đó, một số âm là tối hơn.
- Một **phần dư** là giá trị đo được trừ đi giá trị khớp, theo đúng thứ tự đó, như trong bài *The Line Nobody Is On*. Sách và thư viện gọi nó là **residual**.
- Một điểm của ảnh là $(x, y)$, với $x$ hướng sang phải và $y$ hướng **xuống**.
- Vectơ được viết thành cột.

Bạn làm mọi thứ bằng tay: bạn gõ các số, vectơ và ma trận vào một biểu mẫu, và mỗi lượt làm bài nhận một bộ số khác. Dữ liệu là số nguyên, và mọi đáp án là số nguyên hoặc phân số. Hãy giữ phân số ở dạng phân số, và gõ chúng cũng ở dạng phân số, chẳng hạn `-5/16`. Một ô cũng nhận một tổng, chẳng hạn `1/3 + 1/14`. Bút chì và giấy là đủ.
