## Điểm số thay đổi đều, xác suất thì không

Trước hết là độ dốc (slope) tính theo điểm số (score). Với log-loss, nó là dự đoán trừ đích (target). Câu trả lời đúng là "{% if answer == "yes" %}có{% else %}không{% endif %}", nên đích là {{ three.target }}. Sau đó nhân với đặc trưng (feature), vì $z$ thay đổi $x$ mỗi khi $w$ tăng 1:

$$
\left({{ three.p }} - {{ three.target }}\right) \cdot {{ three.x }} = {{ three.pull }} \cdot {{ three.x }} {{ three.dL }}
$$

Để tìm lần vặn (turn), hãy đi ngược từ xác suất về điểm số. Tỉ lệ cược (odds) $\frac{p}{1 - p}$ là $e^z$. Nó phải đi từ ${{ three.before }}$ đến ${{ three.after }}$, {% if three.more %}tức là gấp ${{ three.times }}$ lần{% else %}tức là chỉ còn ${{ three.times }}$ của số cũ{% endif %}. Vậy điểm số phải thay đổi $\ln {{ three.times }}$, và nó thay đổi $x$ mỗi khi $w$ tăng 1:

$$
\text{lần vặn} = \frac{\ln {{ three.times }} }{ {{- x -}} } \approx {{ three.dw }}
$$

![Xác suất của mẫu của bạn theo lần vặn $w$. Xanh lá: lần vặn của bạn. Đỏ: lần vặn khi mắc lỗi hay gặp, chưa tới mức cần đạt.](figure:along_the_turn)

{% if three.up -%}
Độ dốc âm và lần vặn dương: $w$ lớn hơn làm mất mát (loss) này nhỏ hơn.
{%- else -%}
Độ dốc dương và lần vặn âm: $w$ nhỏ hơn làm mất mát (loss) này nhỏ hơn.
{%- endif %}

Lỗi hay gặp ở đây là lấy thay đổi của xác suất chia cho đặc trưng: $\left({{ three.q }} - {{ three.p }}\right) / {{ three.x }} {{ three.slip }}$. Nhưng $w$ làm thay đổi điểm số, còn xác suất chỉ đi theo điểm số, dọc theo đường cong sigmoid.

Nếu checkpoint này khó hơn mức đáng lẽ, bài luyện tập dành cho nó là *Sure and Wrong*.

## Tiếp theo

Không thể để một mẫu (example) quyết định một mình. Với tất cả các mẫu, $w$ nào là tốt nhất?
