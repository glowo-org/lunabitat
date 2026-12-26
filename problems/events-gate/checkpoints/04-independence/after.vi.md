## Một câu bị lộ, hai câu trả lời đúng

![Trái: tất cả câu hỏi. Phải: chỉ những câu mà A trả lời đúng. Phần tô màu: B trả lời đúng. B giữ nguyên hai điểm của nó. Chỉ tỉ lệ câu bị lộ và câu sạch thay đổi.](figure:b_where_a_is_right)

Trong mỗi nhóm, các câu trả lời độc lập (independent), nên ở đó bạn được nhân. Rồi cộng hai đường đi lại:

$$
{{ three.a }} \cdot {{ two.on }} \cdot {{ three.h }} + {{ three.not_a }} \cdot {{ two.off }} \cdot {{ three.c }} = {{ four.path_leaked }} + {{ four.path_clean }} = {{ four.both }}
$$

Khi bạn biết A đúng, chỉ còn lại những câu hỏi mà A trả lời đúng. Chúng chiếm {{ four.r }} của đề, tức là điểm (score) của A trên tất cả câu hỏi, nên hãy chia cho số đó:

$$
P(\text{B đúng} \mid \text{A đúng}) = \frac{ {{- four.both -}} }{ {{- four.r -}} } {{ four.second_is }}
$$

Trên cả đề, điểm của B chỉ là {{ four.s }}. A không hề giúp B. Nhưng một câu hỏi mà A trả lời đúng thì có nhiều khả năng đã bị lộ (leaked) hơn: ${{ two.both }} / {{ two.right }} {{ four.leak_is }}$, so với {{ three.a }} trên cả đề. Và trên các câu hỏi bị lộ, B cũng trả lời đúng nhiều hơn. Việc câu hỏi bị lộ là một **nguyên nhân chung (common cause)**. Vậy khi hai mô hình cùng đúng ở những câu hỏi giống nhau, điều đó chưa cho thấy chúng suy nghĩ giống nhau: chỉ riêng việc lộ đề cũng đủ gây ra như vậy.

Đề thi thật không đơn giản như thế. Một câu hỏi khó thì khó với cả hai mô hình, và những mô hình học từ cùng các văn bản thường mắc cùng những lỗi. Vì vậy ngay cả trên các câu hỏi sạch (clean), các câu trả lời của chúng thường không độc lập.

Lỗi hay gặp ở đây là nhân hai điểm trên cả đề với nhau: ${{ four.r }} \cdot {{ four.s }} {{ four.slip_is }}$. Cách này chỉ đúng nếu các câu trả lời độc lập khi xét tất cả câu hỏi.

Nếu checkpoint này khó hơn mức đáng lẽ, bài luyện tập dành cho nó là *When Both Cameras Miss*.

## Đã xong khối này

Khi bài kiểm tra này được chấp nhận, bạn đã hoàn thành khối *Events and conditional probability*.

Giờ bạn có thể tìm xác suất của một biến cố (event), tính lại nó khi biết thêm một điều mới, và nói được khi nào hai xác suất được nhân với nhau. *Robust Line Fitting* dùng lại điều này. Bài đó vẽ một đường thẳng qua hai điểm ngẫu nhiên, làm đi làm lại nhiều lần, và hy vọng rằng ít nhất một cặp chỉ gồm những điểm thuộc về đường thẳng cần tìm. Bao nhiêu lần thì đủ? Đó chính là "ít nhất một" của checkpoint 1.

Bài kiểm tra này không yêu cầu viết code. Nếu bạn đã bỏ qua *Keep the Worlds That Fit*, hãy thử nó ngay bây giờ: bạn viết một hàm trả lời được mọi câu hỏi kiểu này.

Khối tiếp theo là *Random variables and expectation*. Ở đó, mỗi trường hợp còn đi kèm một con số, và bạn hỏi giá trị trung bình. Điểm của một mô hình vốn đã là một trung bình như thế: 1 cho mỗi câu trả lời đúng, 0 cho mỗi câu trả lời sai.
