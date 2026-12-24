---
title: Các đường thẳng trong một bức ảnh
label_line: "{% if mode == 'join_first' %}Đường thẳng $l$ đi qua các điểm ảnh $P = ({{ P | join(', ') }})$ và $Q = ({{ Q | join(', ') }})${% else %}Đường thẳng $l$ đi qua $X$ và điểm ảnh $R = ({{ R | join(', ') }})${% endif %}, dưới dạng vectơ $(a, b, c)$ từ trên xuống dưới. Mọi bội khác không đều được chấp nhận"
label_point: "{% if mode == 'join_first' %}Điểm ảnh nơi $l$ cắt đường thẳng $m$ (${{ eq_m }}$){% else %}Điểm ảnh $X$ nơi hai đường thẳng $m$ (${{ eq_m }}$) và $k$ (${{ eq_k }}$) cắt nhau{% endif %}, với $x$ ở ô trên và $y$ ở ô dưới"
label_far: "$m \times n$ với các đường thẳng $m$ (${{ eq_m }}$) và $n$ (${{ eq_n }}$), ba thành phần từ trên xuống dưới. Mọi bội khác không đều được chấp nhận"
---
## Ba con số cho một điểm ảnh, ba con số cho một đường thẳng

Một đường thẳng trong ảnh là tập hợp các điểm ảnh $(x, y)$ thoả mãn $a x + b y + c = 0$. Hãy viết đường thẳng thành vectơ $l = (a, b, c)$, và viết điểm ảnh bằng [toạ độ thuần nhất (homogeneous coordinates)](concept:homogeneous-coordinates), thành $p = (x, y, 1)$. Khi đó vế trái của phương trình là một tích vô hướng,

$$
l \cdot p = a x + b y + c
$$

và **điểm ảnh nằm trên đường thẳng khi và chỉ khi $l \cdot p = 0$**.

Nhân một vectơ với một số khác 0 bất kỳ, kể cả số âm, bạn vẫn có cùng một đường thẳng hay cùng một điểm ảnh. Muốn đọc ra điểm ảnh, hãy chia cho thành phần cuối: $(6, 4, 2)$ là điểm ảnh $(3, 2)$.

## Các đường thẳng của bạn

{% if mode == "join_first" -%}
Bạn có hai điểm ảnh và hai đường thẳng. Đường thẳng $m$ là ${{ eq_m }}$, và đường thẳng $n$ là ${{ eq_n }}$:

$$
P = ({{ P | join(', ') }}) \qquad Q = ({{ Q | join(', ') }}) \qquad m = {{ line_m | tex }} \qquad n = {{ line_n | tex }}
$$
{%- else -%}
Bạn có ba đường thẳng và một điểm ảnh. Đường thẳng $m$ là ${{ eq_m }}$, đường thẳng $k$ là ${{ eq_k }}$, và đường thẳng $n$ là ${{ eq_n }}$:

$$
m = {{ line_m | tex }} \qquad k = {{ line_k | tex }} \qquad n = {{ line_n | tex }} \qquad R = ({{ R | join(', ') }})
$$
{%- endif %}

![Các đường thẳng và {% if mode == "join_first" %}hai điểm ảnh{% else %}điểm ảnh{% endif %} của bạn trên màn hình, $y$ hướng xuống. Hình vuông xám là bức ảnh, gồm các điểm ảnh từ 0 đến 9. Đường thẳng $n$ vẽ nét đứt.](figure:your_lines)

Hai đường thẳng $m$ và $n$ không có điểm ảnh chung nào, vậy mà tích có hướng $m \times n$ vẫn tính được.

## Cần nộp

{% if mode == "join_first" -%}
- Đường thẳng $l$ đi qua $P$ và $Q$: vectơ $(a, b, c)$ của nó, từ trên xuống dưới. Mọi bội khác không của nó đều được chấp nhận.
- Điểm ảnh nơi $l$ cắt $m$: $x$ ở ô trên, $y$ ở ô dưới.
{%- else -%}
- Điểm ảnh $X$ nơi $m$ và $k$ cắt nhau: $x$ ở ô trên, $y$ ở ô dưới.
- Đường thẳng $l$ đi qua $X$ và $R$: vectơ $(a, b, c)$ của nó, từ trên xuống dưới. Mọi bội khác không của nó đều được chấp nhận.
{%- endif %}
- $m \times n$: ba thành phần của nó, từ trên xuống dưới. Ở đây cũng vậy, mọi bội khác không đều được chấp nhận.

Điểm mà hai đường thẳng cắt nhau không nhất thiết có toạ độ nguyên hay nằm trong bức ảnh: toạ độ của nó có thể là phân số, hoặc là số âm.

{% if mode == "join_first" -%}
<!-- hints -->
$P$ và $Q$ đều nằm trên $l$: hai tích vô hướng nào bằng 0?

<!-- hint -->
Điểm ảnh nằm trên cả $l$ lẫn $m$: cũng ý đó?
<!-- /hints -->
{%- else -%}
<!-- hints -->
$X$ nằm trên cả $m$ lẫn $k$: hai tích vô hướng nào bằng 0?

<!-- hint -->
Đường thẳng qua $X$ và $R$: vẫn ý đó?
<!-- /hints -->
{%- endif %}

## Ghi chú

Với đại số ở trường, bạn tìm được cả đường thẳng lẫn điểm ảnh. Nhưng mỗi thứ cũng chỉ là một tích có hướng: trước khi nộp, hãy tìm xem đó là tích nào, và vì sao.

{% if mode == "join_first" -%}
Bạn cần dùng lại $l$ cho đáp số thứ hai, và bội nào của nó cũng được: nếu các thành phần có ước chung, bạn có thể chia bớt trước.
{%- else -%}
Bạn cần dùng lại $X$ để tìm đường thẳng $l$, dưới dạng vectơ ba thành phần, và bội nào của nó cũng được: bạn có thể tính tiếp mà chưa cần chia.
{%- endif %}
