## Cùng trọng số cho cả hai

Trong một ngày bình thường, {{ office[1] }} trong {{ three.all }} trang là trang viết tay. Vậy trọng số (weight) là {{ three.not_w }} cho trang in và {{ three.w }} cho trang viết tay, dù chương trình nào đọc chúng:

$$
\begin{aligned} \text{A:} \quad &{{ three.not_w }} \cdot {{ one.a1 }} + {{ three.w }} \cdot {{ one.a2 }} = {{ three.fair_a }} \\ \text{B:} \quad &{{ three.not_w }} \cdot {{ one.b1 }} + {{ three.w }} \cdot {{ one.b2 }} = {{ three.fair_b }} \end{aligned}
$$

Tỉ lệ đúng trên trang in là một trung bình tính trên những trang mà bạn đã biết loại, và người ta gọi nó là **kỳ vọng có điều kiện (conditional expectation)**. Cùng với các trọng số, những trung bình này cho lại trung bình của toàn bộ.

![Một ngày bình thường ở văn phòng, do A đọc và do B đọc.](figure:same_widths)

Bây giờ, cột của mỗi loại trang ở bên trái rộng bằng ở bên phải, và trong cả hai cột, phần tô màu của A cao hơn. Vì vậy khung của A được tô màu nhiều hơn. Điều này đúng với mọi phần trang viết tay, miễn là nó như nhau cho cả hai chương trình. **Với cùng các trọng số, chương trình nào tốt hơn trên từng loại trang thì cũng tốt hơn về tỉ lệ đúng chung.** Cách so sánh này không thể chọn phải chương trình kém hơn. Còn nếu mỗi chương trình tốt hơn trên một loại trang, thì chỉ phần trang viết tay của chính văn phòng mới cho biết nên lấy chương trình nào.

Bản báo cáo nói {{ three.told_a }} cho A và {{ three.told_b }} cho B. Cả hai con số đều chính xác. Nhưng mỗi số nói về các trang trong phép thử của riêng nó, còn văn phòng quét những trang khác.

Khi huấn luyện một mô hình ngôn ngữ bằng phần thưởng (reward) cũng vậy. Ở đó, người ta theo dõi phần thưởng trung bình của các câu trả lời. Trung bình này cũng có trọng số: bao nhiêu câu hỏi (prompt) là dễ, và bao nhiêu câu là khó. Có thêm câu dễ thì nó tăng, dù mô hình chưa học được gì. Vì vậy, trước khi so sánh hai trung bình, hãy chắc chắn rằng cả hai có cùng các trọng số.

## Chia cho tất cả các trang

Lỗi hay gặp là lấy {{ [office[0], office[1]] | min }}/{{ [office[0], office[1]] | max }} làm trọng số, tức là chia loại trang này cho loại trang kia. Trọng số là một phần của tất cả các trang, nên hãy chia cho {{ three.all }}. Khi đó hai trọng số cộng lại là 1.

## Tiếp theo

Nếu bạn chưa làm, hãy luyện tiếp với *What a Flag Is Worth*. Ở đó, một chương trình làm việc trên hai trang web có tỉ lệ các loại ảnh khác nhau, và bạn tìm xem trên mỗi trang web, câu trả lời của nó đáng tin đến đâu.
