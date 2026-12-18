Một bộ dò cạnh (edge detector) đã đánh dấu vài điểm ảnh dọc theo một vạch kẻ làn đường. Vạch kẻ thẳng, nên các điểm ảnh lẽ ra phải nằm trên một đường thẳng. Nhưng chúng không nằm như vậy. Điểm nào cũng lệch đi một chút, và không có đường thẳng nào đi qua tất cả.

![Năm điểm cạnh của một vạch kẻ thẳng. Mỗi đường màu xám đi qua hai điểm và trượt khỏi ba điểm còn lại. Không đường thẳng nào đi qua cả năm điểm.](figure:nobody_on_it)

Gần như mọi phép đo trong thị giác máy tính đều như thế này. Bạn có nhiều phép đo hơn số ẩn, và nhiễu làm chúng hơi mâu thuẫn nhau. Xem như một hệ phương trình thì hệ này vô nghiệm, và bài *None, One or a Line of Them* sẽ dừng ở đó. Nhưng bạn vẫn cần một đường thẳng. Vì vậy câu hỏi đổi đi. Không còn là "đường thẳng nào đi qua các điểm?" nữa, mà là "đường thẳng nào trượt khỏi chúng ít nhất?"

Bài này trả lời câu hỏi đó theo cách mà phần lớn code thị giác máy tính dùng trước tiên: **bình phương tối thiểu (least squares)**. Mỗi phép đo là một phương trình. Lượng mà một phương trình bị trượt là **phần dư (leftover)** của nó. Bạn chọn các ẩn sao cho tổng bình phương các phần dư nhỏ nhất có thể. Nghe thì giống một cuộc dò tìm, nhưng không phải: lựa chọn tốt nhất là nghiệm của một hệ phương trình nhỏ, và bạn tìm được nó một cách chính xác.

Đây là bài đầu tiên của khối bài về bình phương tối thiểu. Bạn cần phép chiếu của bài *Along the Line and Away from It*, tích $D^\top D$ của bài *Points as Rows*, và phép khử (elimination) của bài *Three Matches, One Affine Map*.

Các quy ước sau dùng cho cả bài:

- Một **phần dư** là giá trị đo được trừ đi giá trị mà phép khớp cho, theo đúng thứ tự đó. Sách và thư viện gọi nó là **residual**.
- Một điểm của ảnh là $(x, y)$, với $x$ hướng sang phải và $y$ hướng **xuống**.
- Vectơ được viết thành cột.

Bạn làm mọi thứ bằng tay: bạn gõ các số, vectơ và ma trận vào một biểu mẫu, và mỗi lượt làm bài nhận một bộ số khác. Dữ liệu là số nguyên. Đáp án là số nguyên hoặc phân số có mẫu nhỏ. Hãy giữ phân số ở dạng phân số, và gõ chúng cũng ở dạng phân số, chẳng hạn `9/7`. Bút chì và giấy là đủ.
