## Bước tác động trước đứng sát điểm

$$
M = BA = {{ show.M | tex }}
$$

Quy trình đưa điểm $x$ tới $B(Ax)$, và $B(Ax) = (BA)\,x$. Vì vậy $A$, bước tác động trước, đứng bên phải, sát với điểm.

![Mảnh ảnh của bạn đi qua $A$, rồi qua $B$. $M$ đưa nó tới cùng chỗ đó chỉ trong một bước.{% if order_shows %} Màu đỏ, nét đứt: nơi $AB$ đưa nó tới.{% endif %}](figure:both_steps)

Hãy đi theo góc $Q$ của checkpoint 1. $A$ đưa nó tới $({{ show.Aq | join(', ') }})$, rồi $B$ đưa điểm đó tới $\left({{ show.Mq | join(', ') }}\right)$. Đó chính là $MQ$.

{% if stated == "nested" -%}
Dòng `out = B @ (A @ x)` đã viết sẵn hai chữ cái theo đúng thứ tự. Lỗi hay gặp ở đây là đổi chỗ chúng chỉ vì $A$ tác động trước.
{%- elif stated == "lines" -%}
Lỗi hay gặp ở đây là viết hai chữ cái theo thứ tự của hai dòng mã, $A$ trước.
{%- else -%}
Lỗi hay gặp ở đây là viết hai chữ cái theo thứ tự của lời mô tả, $A$ trước.
{%- endif %} Làm vậy thì được $AB$, tức là quy trình làm $B$ trước.

Nếu checkpoint này khó hơn mức đáng lẽ, bài luyện tập dành cho nó là *Order of Composition*.

## Tiếp theo

Vẫn hai bước đó thêm một lần nữa, với các điểm được lưu theo cách mà mã thường lưu.
