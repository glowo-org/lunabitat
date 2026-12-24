---
title: "Cơ sở: tấm đánh dấu trong ảnh"
label_c: "Toạ độ tấm đánh dấu $c$ của điểm ảnh $q = ({{ q | join(', ') }})$, với tấm đánh dấu có {% if given == 'edges' %}đỉnh ở điểm ảnh $o = ({{ o | join(', ') }})$ và hai cạnh $e_1 = {{ e1 | tex }}$, $e_2 = {{ e2 | tex }}${% else %}các đỉnh $p_0 = ({{ corners[0] | join(', ') }})$, $p_1 = ({{ corners[1] | join(', ') }})$ và $p_2 = ({{ corners[2] | join(', ') }})${% endif %}: $c_1$, đếm dọc theo cạnh thứ nhất, ở ô trên, và $c_2$, đếm dọc theo cạnh thứ hai, ở ô dưới"
label_pixel: "Điểm ảnh của điểm có toạ độ tấm đánh dấu $\left({{ k1.at | join(', ') }}\right)$, vẫn với tấm đánh dấu đó: $x$ của nó ở ô trên, $y$ của nó ở ô dưới"
---
Một bộ dò (detector) vừa tìm thấy một tấm đánh dấu (marker) hình vuông trong ảnh. Nhìn từ xa, đường viền của nó là một hình bình hành. Tấm của bạn chỉ phủ vài điểm ảnh, để các con số được nhỏ.

{% if given == "edges" -%}
Bộ dò cho biết một đỉnh của tấm đánh dấu, là điểm ảnh $o$, và hai cạnh xuất phát từ đỉnh đó, viết thành vectơ trong ảnh:

$$
o = ({{ o | join(", ") }}) \qquad e_1 = {{ e1 | tex }} \qquad e_2 = {{ e2 | tex }}
$$

![Tấm đánh dấu của bạn trong ảnh: đỉnh $o$, hai cạnh, và điểm ảnh $q$.](figure:your_marker)
{%- else -%}
Bộ dò cho biết ba đỉnh của tấm đánh dấu, là ba điểm ảnh:

$$
p_0 = ({{ corners[0] | join(", ") }}) \qquad p_1 = ({{ corners[1] | join(", ") }}) \qquad p_2 = ({{ corners[2] | join(", ") }})
$$

Có hai cạnh của tấm đánh dấu xuất phát từ $p_0$. Cạnh thứ nhất kết thúc ở $p_1$, cạnh thứ hai kết thúc ở $p_2$.

![Tấm đánh dấu của bạn trong ảnh: ba đỉnh mà bộ dò tìm được, và điểm ảnh $q$.](figure:your_marker)
{%- endif %}

**Toạ độ tấm đánh dấu** (marker coordinates) đếm số cạnh, tính từ đỉnh {{ "$o$" if given == "edges" else "$p_0$" }}: điểm $(c_1, c_2)$ cách đỉnh đó $c_1$ cạnh dọc theo cạnh thứ nhất và $c_2$ cạnh dọc theo cạnh thứ hai. Vậy đỉnh đó là $(0, 0)$, đầu kia của cạnh thứ nhất là $(1, 0)$, và đầu kia của cạnh thứ hai là $(0, 1)$. Toạ độ này dùng được cho cả tờ giấy xung quanh tấm đánh dấu, nên nó có thể là số âm, và có thể là phân số.

## Cần nộp

- Toạ độ tấm đánh dấu của điểm ảnh $q = ({{ q | join(", ") }})$: $c_1$ ở ô trên, $c_2$ ở ô dưới.
- Điểm ảnh của điểm có toạ độ tấm đánh dấu $\left({{ k1.at | join(", ") }}\right)$: $x$ ở ô trên, $y$ ở ô dưới. Toạ độ của điểm ảnh này có thể lẻ một nửa.
