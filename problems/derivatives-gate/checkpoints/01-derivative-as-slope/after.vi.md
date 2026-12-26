## Ngược với độ dốc

![Trái: thay đổi của $w$ (cam) và của mất mát (tím) giữa hai lần đo ở hai bên. Phải: đường thẳng có độ dốc này đi qua điểm ở giữa, và lần vặn của bạn (xanh lá).](figure:slope_and_turn)

Từ $w = {{ one.ws[0] }}$ đến $w = {{ one.ws[2] }}$, trọng số (weight) tăng ${{ one.run }}$, và mất mát (loss) thay đổi ${{ one.rise }}$:

$$
\text{độ dốc} = \frac{ {{- one.losses[2] }} - {{ one.losses[0] -}} }{ {{- one.ws[2] }} - {{ one.first -}} } = \frac{ {{- one.rise -}} }{ {{- one.run -}} } = {{ one.slope }}
$$

Một lần vặn (turn) nhỏ, nhân với độ dốc (slope), là thay đổi của mất mát. Bạn muốn thay đổi đó là $-{{ fall }}$, nên hãy chia:

$$
\text{lần vặn} = \frac{-{{ fall }} }{ {{- one.slope -}} } = {{ one.dw }}
$$

{% if one.climbs -%}
Độ dốc dương: mất mát tăng khi $w$ tăng, nên bạn phải vặn $w$ xuống.
{%- else -%}
Độ dốc âm: mất mát giảm khi $w$ tăng, nên bạn phải vặn $w$ lên.
{%- endif %} Việc huấn luyện vặn mọi trọng số của một mạng theo cách này, mỗi trọng số ngược với độ dốc của nó.

Lỗi hay gặp ở đây là chia ${{ fall }}$ cho độ dốc mà quên dấu trừ. Khi đó bạn vặn $w$ sai chiều, và dọc theo đường thẳng, mất mát tăng ${{ fall }}$.

Nếu checkpoint này khó hơn mức đáng lẽ, bài luyện tập dành cho nó là *Contrast Is a Slope*.

## Tiếp theo

Vẫn trọng số đó, và tác động của nó đến một điểm số (score).
