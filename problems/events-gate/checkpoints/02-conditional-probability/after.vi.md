## Hai điểm đằng sau một điểm

![Đề thi của bạn, chia thành câu hỏi bị lộ và câu hỏi sạch. Xanh dương: A trả lời đúng.](figure:two_scores)

Hãy chỉ nhìn các câu hỏi bị lộ (leaked). Bây giờ chúng là toàn bộ, nên hãy chia cho chúng:

$$
P(\text{A đúng} \mid \text{bị lộ}) = \frac{ {{- two.both -}} }{ {{- two.leaked -}} } = {{ two.on }}
$$

Với các câu hỏi sạch (clean), hãy gạch bỏ những câu bị lộ, ở cả tử số lẫn mẫu số:

$$
P(\text{A đúng} \mid \text{sạch}) = \frac{ {{- two.right }} - {{ two.both -}} }{ {{- two.all }} - {{ two.leaked -}} } = \frac{ {{- two.off_right -}} }{ {{- two.not_leaked -}} } = {{ two.off }}
$$

Bình thường, những người soạn đề sẽ công bố một điểm (score) duy nhất cho A, {{ two.score }}. Con số này trộn lẫn hai điểm rất khác nhau. Trên các câu hỏi bị lộ, những câu mà có thể nó đã thấy đáp án, A trả lời đúng {{ a_leaked }}%, còn trên các câu hỏi sạch thì chỉ {{ a_clean }}%. Một đề thi có câu hỏi bị lộ được gọi là **bị nhiễm (contaminated)**. Nếu bạn muốn biết A sẽ làm tốt đến đâu với những câu chưa ai từng hỏi, con số thứ hai cho bạn biết nhiều hơn.

Lỗi hay gặp ở đây là trả lời {{ two.share }} cho các câu hỏi sạch. Đó là một tỉ lệ của cả đề: những câu vừa sạch vừa được A trả lời đúng. Nhưng bạn được hỏi về tỉ lệ tính riêng trong các câu hỏi sạch.

Nếu checkpoint này khó hơn mức đáng lẽ, bài luyện tập dành cho nó vẫn là *One Token at a Time*.

## Tiếp theo

Mô hình thứ hai. Lần này bạn thấy các câu trả lời của nó, nhưng không thấy câu hỏi nào đã bị lộ.
