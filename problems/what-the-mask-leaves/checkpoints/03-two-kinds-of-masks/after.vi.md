## Từng loại trước, rồi cả hai loại

Hãy chỉ lấy các đoạn văn có mặt nạ nhẹ. Mọi từ của chúng bị che với cùng một xác suất, nên bạn đếm được các khoảng trống như trước. Rồi làm như vậy với các mặt nạ nặng:

$$
\begin{aligned} \text{nhẹ:} \quad & {{ show.of_light }} \\ \text{nặng:} \quad & {{ show.of_heavy }} \end{aligned}
$$

Đây là hai **kỳ vọng có điều kiện (conditional expectation)**: mỗi số là trung bình của những đoạn văn mà bạn đã biết loại. Để có trung bình trên tất cả các đoạn văn, hãy nhân mỗi số với tỉ lệ đoạn văn thuộc loại đó, rồi cộng lại. Đây là một trung bình có trọng số (weighted average), và các tỉ lệ là các trọng số:

$$
{{ show.w }} \cdot {{ show.g_light }} + {{ show.v }} \cdot {{ show.g_heavy }} = {{ show.answer }}
$$

## Xác suất trung bình không phải là đường tắt

Lỗi hay gặp là lấy trung bình của hai xác suất trước: ${{ show.w }} \cdot {{ show.light }} + {{ show.v }} \cdot {{ show.heavy }} = {{ show.middle }}$. Đưa số này vào công thức thì được

$$
{{ show.of_middle }}
$$

Kết quả đó đúng với một chương trình che mỗi từ của mọi đoạn văn với xác suất {{ show.middle }}. Nhưng chương trình của bạn không bao giờ làm như vậy.

![Xanh dương: số khoảng trống trung bình ứng với mọi xác suất. Đáp án của bạn (xanh lá) nằm trên đoạn thẳng nối hai loại mặt nạ của bạn. Xác suất trung bình dẫn tới điểm màu cam trên đường cong.](figure:curve)

Trung bình có trọng số nằm trên đoạn thẳng nối hai điểm. Đường cong thì uốn ra khỏi đoạn thẳng này, vì công thức nhân xác suất với 1 trừ xác suất đó. Vậy **hãy đưa từng xác suất vào công thức trước, rồi mới lấy trung bình**.

## Điều cần nhớ

Khi một thứ khó đếm, hãy tìm những câu hỏi "có" hoặc "không" sao cho mỗi thứ cần đếm được tính đúng một lần, rồi cộng xác suất của các câu trả lời "có". Làm được như vậy là vì [có thể cộng các trung bình với nhau](concept:expectation), kể cả khi các đại lượng phụ thuộc vào nhau.

## Tiếp theo

Lúc nào bạn cũng cộng được. Nhưng bạn chỉ nhân được trong cùng một loại mặt nạ, nơi việc che các từ là độc lập (independent). *When Both Cameras Miss* nói về việc khi nào được phép nhân như vậy. Nếu bạn chưa làm bài đó, hãy luyện nó tiếp theo.
