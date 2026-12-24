## Hướng của $y$ là một phần của đáp án

$$
B = {{ B | tex }}
$$

Các cột là nơi bước này đưa $e_1 = (1, 0)$ và $e_2 = (0, 1)$ tới, trên màn hình có $y$ hướng xuống.

{% if kind != "shear" -%}
Hãy đếm góc trên [đường tròn đơn vị](concept:unit-circle) (unit circle), từ chiều dương trục $x$ về phía chiều dương trục $y$. {% endif -%}
{% if kind == "turn" -%}
Với $y$ hướng xuống, góc tăng dần theo chiều kim đồng hồ. Phép quay của bạn đi {{ words.sense }}, nên nó {% if show.t > 0 %}cộng thêm ${{ deg }}^\circ$ vào góc của mọi mũi tên{% else %}bớt đi ${{ deg }}^\circ$ ở góc của mọi mũi tên{% endif %}: $e_1$ rơi vào góc ${{ show.t }}^\circ$, và $e_2$ rơi vào góc ${{ e2_turned }}^\circ$.
{%- elif kind == "mirror" -%}
Với $y$ hướng xuống, đường thẳng mà bạn thấy chạy từ {{ words.runs }} nằm ở góc ${{ show.s }}^\circ$. Phép đối xứng đưa một mũi tên sang phía bên kia của trục đối xứng, và góc giữa mũi tên với trục vẫn như cũ. Vì vậy $e_1$ rơi vào góc ${{ show.double }}^\circ$, gấp đôi góc của trục đối xứng, và $e_2$ rơi vào góc ${{ show.e2_at }}^\circ$.
{%- elif axis == "x" -%}
Với $y$ hướng xuống, điểm ở phía trên gốc toạ độ ${{ dist }}$ đơn vị là $({{ show.start | join(', ') }})$, và nó trượt tới $({{ show.end | join(', ') }})$. Phép trượt dọc trục $x$ dời mỗi điểm đi một đoạn bằng $k$ nhân với $y$ của nó, nên $k \cdot {{ "(" ~ show.across ~ ")" if show.across < 0 else show.across }} = {{ show.move }}$ và $k = {{ show.k }}$. $e_1$ đứng yên, còn $e_2$ có $y = 1$ nên rơi vào $(k, 1)$.
{%- else -%}
Với $y$ hướng xuống, một điểm mà bạn thấy đi {{ words.toward }} là đi về phía $y$ {{ "dương" if show.move > 0 else "âm" }}: điểm $({{ show.start | join(', ') }})$ trượt tới $({{ show.end | join(', ') }})$. Phép trượt dọc trục $y$ dời mỗi điểm đi một đoạn bằng $k$ nhân với $x$ của nó, nên $k \cdot {{ show.across }} = {{ show.move }}$ và $k = {{ show.k }}$. $e_2$ đứng yên, còn $e_1$ có $x = 1$ nên rơi vào $(1, k)$.
{%- endif %}

![Nơi $e_1$ và $e_2$ (mờ) rơi tới. Trái: trên màn hình của bạn. Phải: cùng lời mô tả đó trên giấy kẻ ô, nơi $e_2$ hướng lên.](figure:landed)

Lỗi hay gặp ở đây là nghĩ như trên giấy kẻ ô, nơi $y$ hướng lên. Ở đó, cùng lời mô tả ấy lại cho một ma trận khác:

$$
B' = {{ show.other_frame | tex }}
$$

Nếu checkpoint này khó hơn mức đáng lẽ, bài luyện tập dành cho nó là *Rotation, Scale, Shear, Mirror*.

## Tiếp theo

Cả hai bước của quy trình gộp thành một ma trận.
