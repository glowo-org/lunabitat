---
title: Phần còn lại
label_r: "Phần $r$ của $v = {{ v | tex }}$ vuông góc với $d = {{ d | tex }}$"
label_dist: "Khoảng cách từ $Q = ({{ (Q_t if mode == 'reverse' else Q) | join(', ') }})$ tới đường thẳng đi qua $A = ({{ A | join(', ') }})$ và $B = ({{ B | join(', ') }})$"
---
## Phần kia

Bạn đã tìm được cái bóng $p$ của $v$ trên $d$. Bây giờ hãy tìm phần kia của phép tách $v = p + r$: phần $r$, với $r \cdot d = 0$. Các vectơ vẫn như trước:

$$
v = {{ v | tex }} \qquad d = {{ d | tex }}
$$

## Một điểm và một đường thẳng

**Khoảng cách** từ một điểm tới một đường thẳng là khoảng cách tới điểm gần nhất của đường thẳng, gọi là **chân đường vuông góc** (foot of the perpendicular): đoạn thẳng nối chân với điểm đã cho vuông góc với đường thẳng.

{% if mode == "forward" -%}
Đường thẳng của bạn đi qua $A = ({{ A | join(', ') }})$ và $B = ({{ B | join(', ') }})$. Điểm là $Q = ({{ Q | join(', ') }})$.

![Đường thẳng qua $A$ và $B$, và điểm $Q$.{% if dim == 3 %} Các đường nét đứt nối mỗi điểm với sàn, tức mặt phẳng $z = 0$.{% endif %}](figure:your_line)
{%- else -%}
Đường thẳng của bạn đi qua $A = ({{ A | join(', ') }})$ và $B = ({{ B | join(', ') }})$. Điểm là $Q = ({{ Q_t | join(', ') }})$, nhưng một toạ độ của nó đã bị mất: đó là một số $t$ nào đó. Bù lại, bạn biết chân đường vuông góc hạ từ $Q$ xuống đường thẳng: $F = ({{ F | join(', ') }})$.

![Đường thẳng qua $A$ và $B$, và chân $F$. Khi chưa biết $t$, $Q$ có thể nằm ở bất kỳ đâu trên đường nét đứt màu cam.{% if dim == 3 %} Các đường nét đứt màu xám nối mỗi điểm với sàn, tức mặt phẳng $z = 0$.{% endif %}](figure:your_line)
{%- endif %}

## Cần nộp

- $r$: {{ dim }} thành phần của nó, toạ độ thứ nhất ở trên cùng.
- Khoảng cách từ $Q$ tới đường thẳng: một số, không bao giờ âm.

{% if mode == "forward" -%}
<!-- hints -->
Chân đường vuông góc của $Q$ trên $AB$?

<!-- hint -->
Thử đặt hệ quy chiếu khi $A$ là gốc toạ độ.
<!-- /hints -->
{%- else -%}
<!-- hints -->
Góc giữa $FQ$ và đường thẳng?

<!-- hint -->
Góc vuông: tích vô hướng nào bằng 0, và trong đó còn ẩn nào?
<!-- /hints -->
{%- endif %}
