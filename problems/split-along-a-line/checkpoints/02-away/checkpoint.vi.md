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
Về khoảng cách: bạn vừa tách một vectơ thành cái bóng và phần còn lại. Liệu khoảng cách này có phải là độ dài của một phần còn lại như thế? Nếu vậy thì không cần phương trình đường thẳng.

<!-- hint -->
Đường thẳng này không đi qua gốc toạ độ, nhưng nó đi qua $A$. Hãy dời mọi thứ theo $-A$: không khoảng cách nào thay đổi. Lúc này cái gì đóng vai $v$, cái gì đóng vai $d$?
<!-- /hints -->
{%- else -%}
<!-- hints -->
Về khoảng cách, hãy tìm $t$ trước. Bạn biết $F$, chân đường vuông góc. Điều đó cho bạn biết gì về đoạn thẳng từ $F$ tới $Q$?

<!-- hint -->
Đoạn đó vuông góc với đường thẳng, nên tích vô hướng của nó với hướng $B - A$ bằng 0, và ở đó chỉ còn $t$ là ẩn. Khi đó bạn có $Q$, còn điểm gần nhất trên đường thẳng thì bạn đã có sẵn.
<!-- /hints -->
{%- endif %}
