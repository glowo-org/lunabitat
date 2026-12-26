## Không câu nào, và ít nhất một câu

![Trái: đề thi của bạn, mỗi ô vuông là {% if mode == "percent" %}1% số câu hỏi{% else %}một câu hỏi{% endif %}. Tím: đã bị lộ. Có chấm: câu khó. Phải: tất cả câu hỏi cùng câu hỏi nối tiếp của chúng. Tím: ít nhất một trong hai câu đã bị lộ. Xanh lá: bên trái là câu sạch và không khó, bên phải là không câu nào bị lộ.](figure:none_is_green)

Một câu hỏi có thể đã bị lộ (leaked), và cũng có thể khó. Hãy cộng số câu bị lộ với số câu khó. Những câu thuộc cả hai loại, {{ one.both }}, lúc này được tính hai lần trong tổng, nên hãy bớt chúng đi một lần:

$$
{{ one.leaked }} + {{ one.hard }} - {{ one.both }} = {{ one.marked }} \qquad\quad {{ one.all }} - {{ one.marked }} = {{ one.rest }}{% if mode != "percent" %} \qquad\quad \frac{ {{- one.rest -}} }{ {{- n -}} } = {{ one.neither }}{% endif %}
$$

Với một câu hỏi và câu hỏi nối tiếp (follow-up) của nó, hãy bắt đầu từ "không câu nào", vì chỉ có một đường đi dẫn tới đó: câu hỏi sạch (clean), rồi câu hỏi nối tiếp của nó cũng không bị lộ.

$$
{{ one.not_a }} \cdot {{ one.not_m }} = {{ one.none }} \qquad\quad 1 - {{ one.none }} = {{ one.some }}
$$

**"Không câu nào" và "ít nhất một câu" luôn cộng lại thành 1.** Vậy hãy tìm cái nào dễ hơn, rồi lấy 1 trừ đi nó.

Với những người soạn đề, điều này có nghĩa gì? Nếu bỏ hết những câu hỏi đã bị lộ, hoặc có câu hỏi nối tiếp đã bị lộ, họ mất {{ one.some_pct }} số câu của đề, chứ không chỉ {{ one.a_pct }}.

Lỗi hay gặp ở đây là dừng lại ở {{ one.leaked }} + {{ one.hard }}, trong khi ở đó những câu thuộc cả hai loại được tính hai lần. Khi ấy đáp án thứ nhất thành {{ one.twice }}.

Nếu checkpoint này khó hơn mức đáng lẽ, bài luyện tập dành cho nó là *One Token at a Time*.

## Tiếp theo

Vẫn đề thi đó, và mô hình đầu tiên làm đề.
