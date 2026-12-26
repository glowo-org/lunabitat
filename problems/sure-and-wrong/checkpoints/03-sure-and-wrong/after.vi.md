## Logarit triệt tiêu đoạn phẳng

Tại điểm số (score) của bạn, $p = {{ show.q }}$. Mất mát (loss) phụ thuộc vào $p$, và $p$ phụ thuộc vào $z$. Vậy mỗi độ dốc (slope) là một tích: độ dốc của mất mát tính theo $p$, nhân với độ dốc của hàm sigmoid, $p\,(1 - p)$.

$$
\begin{aligned} \text{sai số bình phương:} \quad & {% if show.bird %}-2(1 - p) \cdot p\,(1 - p){% else %}2p \cdot p\,(1 - p){% endif %} = {{ show.sq }} \\[0.9em] \text{log-loss:} \quad & {% if show.bird %}-\frac{1}{p} \cdot p\,(1 - p) = -(1 - p){% else %}\frac{1}{1 - p} \cdot p\,(1 - p) = p{% endif %} = {{ show.lg }} \end{aligned}
$$

{% if show.bird -%}
Dấu trừ trong $-2(1 - p)$ đến từ bên trong bình phương: $1 - p$ có độ dốc $-1$. Cả hai độ dốc đều âm, nên cả hai mất mát giảm khi điểm số tăng: việc huấn luyện nâng điểm số lên.
{%- else -%}
Trong $-\ln(1 - p)$, biểu thức bên trong $1 - p$ có độ dốc $-1$, và hai dấu trừ triệt tiêu. Cả hai độ dốc đều dương, nên cả hai mất mát giảm khi điểm số giảm: việc huấn luyện hạ điểm số xuống.
{%- endif %}

Mạng rất chắc chắn, nên bạn đang ở trên một đoạn phẳng của hàm sigmoid: {% if show.bird %}$p${% else %}$1 - p${% endif %} nhỏ, và nó là một thừa số của độ dốc. Trong sai số bình phương (squared error), thừa số nhỏ này còn nguyên, và hầu như không gì lọt qua được. Trong log-loss, logarit đem lại thừa số {% if show.bird %}$\frac{1}{p}${% else %}$\frac{1}{1 - p}${% endif %}, lớn cũng vì chính lý do đó. Hai thừa số triệt tiêu nhau.

![Cả hai hàm mất mát theo điểm số. {% if show.arrow %}Hai mũi tên cho thấy mỗi hàm mất mát{% else %}Mũi tên cho thấy log-loss{% endif %} kéo điểm số của bạn về phía câu trả lời đúng mạnh đến đâu.{% if not show.arrow %} Lực kéo của sai số bình phương quá nhỏ để vẽ mũi tên: hình chỉ ghi con số của nó.{% endif %} Khi ra xa ở phía sai, sai số bình phương đi ngang, còn log-loss gần như là một đường thẳng.](figure:over_the_score)

Vậy log-loss kéo bức ảnh của bạn mạnh gấp khoảng {{ show.factor }} lần sai số bình phương.

Lỗi hay gặp là dừng lại ở độ dốc tính theo $p$. Với sai số bình phương, đó là {% if show.bird %}$-2(1 - p)${% else %}$2p${% endif %}, và nó trông lớn. Nhưng việc huấn luyện tác động lên điểm số, còn $p$ chỉ thay đổi theo qua hàm sigmoid đang phẳng.

## Tiếp theo

Việc huấn luyện cũng không dời thẳng điểm số được. Nó thay đổi các **trọng số (weight)** của mạng. Mất mát làm gì với một trọng số?
