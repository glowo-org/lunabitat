---
title: Chắc chắn mà sai
label_sq: "Độ dốc của sai số bình phương tính theo $z$, tại $z = {{ show.z3 }}$"
label_lg: "Độ dốc của log-loss tính theo $z$, tại $z = {{ show.z3 }}$"
---
{% if show.bird -%}
Bức ảnh này có chim, và mạng cho nó điểm số (score) $z = {{ show.z3 }}$. Vậy mạng gần như chắc chắn là không có chim, và nó sai.

Một câu trả lời như vậy phải trả giá bao nhiêu? Có hai hàm mất mát (loss) hay dùng: sai số bình phương (squared error) và log-loss. Với một ảnh có chim, chúng là
{%- else -%}
Bức ảnh này không có chim, và mạng cho nó điểm số (score) $z = {{ show.z3 }}$. Vậy mạng gần như chắc chắn là có chim, và nó sai.

Một câu trả lời như vậy phải trả giá bao nhiêu? Có hai hàm mất mát (loss) hay dùng: sai số bình phương (squared error) và log-loss. Với một ảnh không có chim, chúng là
{%- endif %}

$$
\text{sai số bình phương} = {% if show.bird %}(1 - p)^2{% else %}p^2{% endif %} \qquad\qquad \text{log-loss} = {% if show.bird %}-\ln p{% else %}-\ln(1 - p){% endif %}
$$

![Hai hàm mất mát với một ảnh {% if show.bird %}có{% else %}không có{% endif %} chim. Cả hai bằng 0 khi $p$ bằng {% if show.bird %}1{% else %}0{% endif %}, và cả hai tăng khi $p$ rời xa số đó.](figure:two_losses)

Việc huấn luyện đẩy điểm số về nơi có mất mát nhỏ hơn. Độ dốc (slope) của mất mát tính theo $z$ cho biết nó đẩy mạnh đến đâu: nếu độ dốc gần 0, điểm số hầu như không dời đi.

Ở đây có thêm một độ dốc chưa gặp: độ dốc của $\ln u$ tính theo $u$ là $\frac{1}{u}$.

## Cần nộp

- Độ dốc của sai số bình phương tính theo $z$.
- Độ dốc của log-loss tính theo $z$.

Ghi cả hai kèm dấu, cho bức ảnh của bạn tại $z = {{ show.z3 }}$.

<!-- hints -->
Bạn đã biết $z$ làm $p$ thay đổi ra sao.

<!-- hint -->
$1 - p$ cũng có độ dốc riêng của nó.
<!-- /hints -->
