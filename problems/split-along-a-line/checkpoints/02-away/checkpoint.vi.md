---
title: Phần còn lại
label_r: "Phần $r$ của $v = {{ v | tex }}$ vuông góc với $d = {{ d | tex }}$"
label_dist: "Khoảng cách từ $Q = ({{ (Q_t if mode == 'reverse' else Q) | join(', ') }})$ tới đường thẳng đi qua $A = ({{ A | join(', ') }})$ và $B = ({{ B | join(', ') }})$"
---
## Phần kia

Vẫn là các vectơ như trước:

$$
v = {{ v | tex }} \qquad d = {{ d | tex }}
$$

![$v$ và $d$ của bạn, và cái bóng $p$ bạn đã tìm (tím).{% if dim == 3 %} Các đường nét đứt nối mỗi điểm với sàn, tức mặt phẳng $z = 0$, thẳng phía trên hoặc phía dưới nó.{% endif %}{% if short_known %} Ở đây $p$ rất ngắn: $v$ gần như vuông góc với $d$.{% endif %}](figure:known_split)

Bạn đã tìm được cái bóng $p$. Bây giờ hãy cho phần còn lại của phép tách $v = p + r$: phần $r$, với $r \cdot d = 0$.

## Một điểm và một đường thẳng

Một đường thẳng trong ảnh hiếm khi đi qua gốc toạ độ. Câu hỏi thường gặp về nó là: điểm này cách đường thẳng bao xa?

**Khoảng cách** từ một điểm tới một đường thẳng là khoảng cách tới điểm gần nhất của đường thẳng. Điểm gần nhất đó là **chân đường vuông góc** (foot of the perpendicular): đoạn thẳng từ chân tới điểm vuông góc với đường thẳng.

{% if mode == "forward" -%}
Đường thẳng của bạn đi qua $A = ({{ A | join(', ') }})$ và $B = ({{ B | join(', ') }})$. Điểm là $Q = ({{ Q | join(', ') }})$.

![Đường thẳng qua $A$ và $B$, và điểm $Q$.{% if dim == 3 %} Các đường nét đứt nối mỗi điểm với sàn, tức mặt phẳng $z = 0$, thẳng phía trên hoặc phía dưới nó.{% endif %}](figure:your_line)
{%- else -%}
Đường thẳng của bạn đi qua $A = ({{ A | join(', ') }})$ và $B = ({{ B | join(', ') }})$. Điểm là $Q = ({{ Q_t | join(', ') }})$, nhưng một toạ độ của nó đã bị mất: bạn chỉ biết đó là một số $t$ nào đó. Điều bạn biết là chân đường vuông góc hạ từ $Q$ xuống đường thẳng: $F = ({{ F | join(', ') }})$.

![Đường thẳng qua $A$ và $B$, và chân $F$. Khi chưa biết $t$, $Q$ có thể nằm ở bất kỳ đâu trên đường nét đứt màu cam.{% if dim == 3 %} Các đường nét đứt màu xám nối mỗi điểm với sàn, tức mặt phẳng $z = 0$, thẳng phía trên hoặc phía dưới nó.{% endif %}](figure:your_line)
{%- endif %}

$Q$ cách đường thẳng bao xa?

## Cần nộp

- $r$: {{ dim }} thành phần của nó, toạ độ thứ nhất ở trên cùng.
- Khoảng cách: một số, không bao giờ âm.

{% if mode == "forward" -%}
## Ghi chú

Checkpoint 1 nói về một đường thẳng đi qua gốc toạ độ. Nếu bạn dời mọi điểm theo cùng một vectơ, không khoảng cách nào thay đổi.
{%- endif %}
