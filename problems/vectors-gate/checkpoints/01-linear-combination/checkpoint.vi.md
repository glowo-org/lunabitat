---
title: Tổ hợp tuyến tính
label_P: "Điểm $P = A + s\,(B - A) + t\,(C - A)$ với $s = {{ s_tex }}$ và $t = {{ t_tex }}$, trong đó $A = ({{ A | join(', ') }})$, $B = ({{ B | join(', ') }})$ và $C = ({{ C | join(', ') }})$: các toạ độ $x$, $y$, $z$ từ trên xuống dưới"
label_s: "Hệ số $s$ của $B - A$ trong $P = A + s\,(B - A) + t\,(C - A)$, với $P = ({{ P_tex | join(', ') }})$, $A = ({{ A | join(', ') }})$, $B = ({{ B | join(', ') }})$ và $C = ({{ C | join(', ') }})$"
label_t: "Hệ số $t$ của $C - A$ trong cùng phương trình đó"
---
Một tam giác trong không gian có các đỉnh

$$
A = ({{ A | join(', ') }}) \qquad B = ({{ B | join(', ') }}) \qquad C = ({{ C | join(', ') }})
$$

![Tam giác của bạn, với hai cạnh $B - A$ (xanh dương) và $C - A$ (cam) vẽ thành mũi tên.{% if mode == "reverse" %} Điểm xanh lá là $P$.{% endif %}](figure:combination_givens)

Chỉ cần chọn đúng hai số $s$ và $t$, bạn tới được bất kỳ điểm $P$ nào của mặt phẳng chứa tam giác:

$$
P = A + s\,(B - A) + t\,(C - A)
$$

{% if mode == "forward" -%}
Ở đây $s = {{ s_tex }}$ và $t = {{ t_tex }}$.

## Cần nộp

Điểm $P$: các toạ độ $x$, $y$ và $z$ của nó, từ trên xuống dưới.
{%- else -%}
Ở đây $P = ({{ P_tex | join(', ') }})$, một điểm của mặt phẳng đó.

## Cần nộp

Hai số $s$ và $t$ của điểm $P$ này.
{%- endif %}
