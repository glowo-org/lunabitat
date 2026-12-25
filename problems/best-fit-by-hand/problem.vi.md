Một bộ dò cạnh (edge detector) đã đánh dấu vài điểm ảnh dọc theo một vạch kẻ làn đường. Vạch kẻ thẳng, nên đúng ra các điểm ảnh này phải nằm trên một đường thẳng. Thực tế thì không: điểm nào cũng lệch đi một chút, và không có đường thẳng nào đi qua tất cả.

![Năm điểm cạnh của một vạch kẻ thẳng. Mỗi đường màu xám đi qua hai điểm và lệch khỏi ba điểm còn lại.](figure:nobody_on_it)

Gần như mọi phép đo trong thị giác máy tính đều như vậy: số phép đo nhiều hơn số ẩn, và nhiễu làm chúng hơi mâu thuẫn với nhau. Nếu viết thành một hệ phương trình thì hệ đó vô nghiệm. Nhưng bạn vẫn cần một đường thẳng. Vì vậy câu hỏi không còn là "đường thẳng nào đi qua các điểm?", mà là "đường thẳng nào lệch khỏi các điểm ít nhất?"

Mục tiêu của bài này là tự tay tìm ra chính xác đáp án tốt nhất đó, và hiểu vì sao không đáp án nào khác tốt hơn. Nghe thì như phải dò trong vô số đường thẳng. Thật ra không cần: những sai lệch mà đường thẳng tốt nhất để lại tuân theo một quy tắc đơn giản, và quy tắc đó dẫn bạn thẳng tới nó. Dù bạn đo thứ gì, quy tắc vẫn không đổi. Phương pháp này tên là **bình phương tối thiểu (least squares)**: làm cho tổng bình phương các sai lệch nhỏ nhất có thể.

Bạn cần biết [phép chiếu](concept:vector-projection) của bài *Along the Line and Away from It*, phép [chuyển vị (transpose)](concept:matrix-transpose) và tích $D^\top D$ của bài *Points as Rows*, và [phép khử (elimination)](concept:gaussian-elimination) của bài *Three Matches, One Affine Map*.

Phần sai lệch ở mỗi phép đo gọi là **phần dư (leftover)**: giá trị đo được trừ đi giá trị mà phép khớp cho ra, theo đúng thứ tự đó. Sách và thư viện gọi nó là **residual**. Vectơ được viết thành cột.

Bạn gõ đáp án vào một biểu mẫu, và mỗi lượt làm bài nhận một bộ số khác. Đáp án là số nguyên hoặc phân số có mẫu nhỏ. Phân số thì gõ ở dạng phân số, chẳng hạn `9/7`.
