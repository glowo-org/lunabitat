---
title: "Cơ sở: tấm đánh dấu trong ảnh"
label_c: "Toạ độ tấm đánh dấu $c$ của điểm ảnh $q = ({{ q | join(', ') }})$, với tấm đánh dấu có {% if given == 'edges' %}đỉnh ở điểm ảnh $o = ({{ o | join(', ') }})$ và hai cạnh $e_1 = {{ e1 | tex }}$, $e_2 = {{ e2 | tex }}${% else %}các đỉnh $p_0 = ({{ corners[0] | join(', ') }})$, $p_1 = ({{ corners[1] | join(', ') }})$ và $p_2 = ({{ corners[2] | join(', ') }})${% endif %}: $c_1$, đếm dọc theo cạnh thứ nhất, ở ô trên, và $c_2$, đếm dọc theo cạnh thứ hai, ở ô dưới"
label_pixel: "Điểm ảnh của điểm có toạ độ tấm đánh dấu $\left({{ k1.at | join(', ') }}\right)$, vẫn với tấm đánh dấu đó: $x$ của nó ở ô trên, $y$ của nó ở ô dưới"
---
Một bộ dò (detector) đã tìm thấy một tấm đánh dấu (marker) hình vuông trong một bức ảnh. Tấm đánh dấu ở xa máy ảnh, nên nó nhỏ trong ảnh, và đường viền của nó là một hình bình hành: nhìn từ xa, các cạnh song song vẫn song song. Một tấm đánh dấu thật phủ nhiều điểm ảnh hơn thế nhiều. Tấm của bạn rất nhỏ, để các con số được nhỏ.

{% if given == "edges" -%}
Bộ dò báo về một đỉnh của tấm đánh dấu, điểm ảnh $o$, và hai cạnh bắt đầu ở đỉnh đó, viết thành vectơ của ảnh:

$$
o = ({{ o | join(", ") }}) \qquad e_1 = {{ e1 | tex }} \qquad e_2 = {{ e2 | tex }}
$$

![Tấm đánh dấu của bạn trong ảnh: đỉnh $o$ của nó, hai cạnh của nó, và điểm ảnh $q$.](figure:your_marker)
{%- else -%}
Bộ dò báo về ba đỉnh của tấm đánh dấu, là ba điểm ảnh:

$$
p_0 = ({{ corners[0] | join(", ") }}) \qquad p_1 = ({{ corners[1] | join(", ") }}) \qquad p_2 = ({{ corners[2] | join(", ") }})
$$

Hai cạnh của tấm đánh dấu bắt đầu ở $p_0$. Cạnh thứ nhất kết thúc ở $p_1$, và cạnh thứ hai kết thúc ở $p_2$.

![Tấm đánh dấu của bạn trong ảnh: ba đỉnh mà bộ dò báo về, và điểm ảnh $q$.](figure:your_marker)
{%- endif %}

## Toạ độ tấm đánh dấu

Tấm đánh dấu có toạ độ của riêng nó, gọi là toạ độ tấm đánh dấu (marker coordinates). Chúng đếm số **cạnh** tính từ đỉnh {{ "$o$" if given == "edges" else "$p_0$" }}: điểm $(c_1, c_2)$ cách đỉnh đó $c_1$ cạnh dọc theo cạnh thứ nhất và $c_2$ cạnh dọc theo cạnh thứ hai. Vậy đỉnh đó là $(0, 0)$, đầu kia của cạnh thứ nhất là $(1, 0)$, và đầu kia của cạnh thứ hai là $(0, 1)$.

Các toạ độ này kéo dài ra ngoài tấm đánh dấu, khắp cả tờ giấy mà nó được in lên. Chúng có thể là số âm, và có thể là phân số.

Trên tờ giấy còn có hai thứ nữa. Một giọt mực được nhìn thấy ở điểm ảnh $q = ({{ q | join(", ") }})$. Và một dấu chữ thập nhỏ được in ở toạ độ tấm đánh dấu $\left({{ k1.at | join(", ") }}\right)$.

## Cần nộp

- Toạ độ tấm đánh dấu của điểm ảnh $q$: $c_1$ ở ô trên, $c_2$ ở ô dưới. Phân số thì gõ đúng như nó, ví dụ `9/7`.
- Điểm ảnh của dấu chữ thập: $x$ của nó ở ô trên, $y$ của nó ở ô dưới. Một toạ độ có thể là số bán nguyên: hãy gõ nó là `25/2` hoặc `12.5`.

Cả hai phải chính xác.
