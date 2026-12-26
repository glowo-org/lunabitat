## Câu trả lời cho biết gì về câu hỏi của nó

![Tất cả câu hỏi, vẽ hai lần. Tím: đã bị lộ. Trái: xếp thành câu bị lộ và câu sạch. Phải: xếp theo câu trả lời của B. Đường nét đứt là tỉ lệ câu hỏi bị lộ trong cả đề.](figure:sorted_twice)

B trả lời đúng cả câu hỏi bị lộ (leaked) lẫn câu hỏi sạch (clean), nên có hai đường đi dẫn tới một câu trả lời đúng. Hãy chia đường đi qua câu bị lộ cho tổng của cả hai:

$$
P(\text{bị lộ} \mid \text{B đúng}) = \frac{ {{- three.a }} \cdot {{ three.h -}} }{ {{- three.a }} \cdot {{ three.h }} + {{ three.not_a }} \cdot {{ three.c -}} } = \frac{ {{- three.right_leaked -}} }{ {{- three.right -}} } {{ three.good_is }}
$$

Với câu trả lời sai cũng vậy:

$$
P(\text{bị lộ} \mid \text{B sai}) = \frac{ {{- three.a }} \cdot {{ three.not_h -}} }{ {{- three.a }} \cdot {{ three.not_h }} + {{ three.not_a }} \cdot {{ three.not_c -}} } = \frac{ {{- three.wrong_leaked -}} }{ {{- three.wrong -}} } {{ three.bad_is }}
$$

Trước khi bạn xem câu trả lời, xác suất để câu hỏi đã bị lộ là {{ three.a }}. Một câu trả lời đúng làm nó tăng lên, vì B trả lời đúng nhiều hơn trên các câu hỏi bị lộ. Một câu trả lời sai làm nó giảm xuống. Vậy một câu trả lời đúng chưa chứng tỏ B tự làm được: có thể B chỉ nhớ lại đáp án.

Lỗi hay gặp ở đây là trả lời {{ three.h }} cho trường hợp B đúng. Đó là tỉ lệ B trả lời đúng khi câu hỏi đã bị lộ. Bạn được hỏi theo chiều ngược lại: khi B trả lời đúng, xác suất để câu hỏi đã bị lộ là bao nhiêu.

Nếu checkpoint này khó hơn mức đáng lẽ, bài luyện tập dành cho nó là *What a Flag Is Worth*.

## Tiếp theo

Vẫn đề thi đó một lần nữa, và cả hai mô hình cùng lúc.
