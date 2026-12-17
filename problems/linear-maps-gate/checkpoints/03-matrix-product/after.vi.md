## Kết quả cho thấy điều gì

$$
M = BA = {{ show.M | tex }}
$$

Bước tác động trước đứng sát điểm. Quy trình đưa $x$ tới $B(Ax)$, và $B(Ax) = (BA)\,x$. {% if stated == "nested" -%}
Dòng `out = B @ (A @ x)` đã có sẵn dạng này, nên bạn đọc tích thẳng từ nó. Nói bằng lời, cùng quy trình đó là "$A$ trước, rồi $B$": lời nói gọi tên hai chữ cái theo thứ tự ngược với tích.
{%- elif stated == "lines" -%}
Hai dòng mã gọi tên $A$ trước, còn tích viết nó sau cùng. Các dòng mã chạy lần lượt theo thời gian, còn tích của các ánh xạ được đọc từ phải sang trái.
{%- else -%}
Lời mô tả gọi tên $A$ trước, còn tích viết nó sau cùng: tích của các ánh xạ được đọc từ phải sang trái.
{%- endif %}

![Mảnh ảnh đi qua $A$, rồi qua $B$. $M$ đưa nó tới cùng chỗ đó chỉ trong một bước. Màu đỏ, nét đứt: nơi $AB$, thứ tự ngược lại, đưa nó tới.](figure:both_steps)

Tích còn lại, $AB$, là quy trình làm $B$ trước. Nó là một ma trận khác, và nó đặt mảnh ảnh vào một chỗ khác.

Hãy theo góc $Q$ của checkpoint 1 để kiểm tra $M$ của bạn. $A$ đã đưa $Q$ tới $({{ show.Aq | join(', ') }})$, và $B$ đưa điểm đó tiếp tới $\left({{ show.Mq | join(', ') }}\right)$. $MQ$ là cùng chỗ đó, tới được chỉ trong một bước.

Nếu checkpoint này khó hơn mức đáng lẽ, bài luyện tập dành cho nó là *Order of Composition*.

## Tiếp theo

Vẫn hai bước đó một lần nữa, cho các điểm được lưu theo cách mà mã lưu chúng.
