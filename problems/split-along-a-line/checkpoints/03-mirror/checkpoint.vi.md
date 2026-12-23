---
title: Phía bên kia
label_m: "Ảnh đối xứng $m$ của $v = {{ v | tex }}$ qua đường thẳng đi qua gốc toạ độ dọc theo $d = {{ d | tex }}$"
label_q: "Ảnh đối xứng ${{ X_name }}'$ của ${{ X_name }} = ({{ X | join(', ') }})$ qua đường thẳng đi qua $A = ({{ A | join(', ') }})$ và $B = ({{ B | join(', ') }})$"
---
## Một tấm gương trên đường thẳng

Đặt một tấm gương lên một đường thẳng. Một điểm và **ảnh đối xứng** (mirror image) của nó nằm trên cùng một đường vuông góc với đường thẳng, ở hai phía đối nhau, và cách đường thẳng một khoảng bằng nhau.{% if dim == 3 %} Trong 3D, đây là phép quay nửa vòng quanh đường thẳng.{% endif %}

![Một điểm (cam) và ảnh đối xứng của nó (xanh mòng két). Đường thẳng vuông góc với đoạn nối chúng và cắt đoạn đó thành hai nửa bằng nhau.](figure:mirror_idea)

## Vectơ

$$
v = {{ v | tex }} \qquad d = {{ d | tex }}
$$

Hãy tìm ảnh đối xứng $m$ của $v$ qua đường thẳng đi qua gốc toạ độ dọc theo $d$: vectơ có đầu mút là ảnh của đầu mút của $v$.

## Điểm

{% if mode == "forward" -%}
Đường thẳng đi qua $A = ({{ A | join(', ') }})$ và $B = ({{ B | join(', ') }})$, và điểm là $Q = ({{ Q | join(', ') }})$, như trước. Hãy tìm ảnh đối xứng $Q'$ của $Q$ qua đường thẳng này.
{%- else -%}
Đường thẳng vẫn đi qua $A = ({{ A | join(', ') }})$ và $B = ({{ B | join(', ') }})$. Lần này là một điểm mới, và chân đường vuông góc của nó không được cho: $R = ({{ X | join(', ') }})$. Hãy tìm ảnh đối xứng $R'$ của $R$ qua đường thẳng này.
{%- endif %}

![Đường thẳng qua $A$ và $B$, và ${{ X_name }}$.{% if dim == 3 %} Các đường nét đứt nối mỗi điểm với sàn, tức mặt phẳng $z = 0$.{% endif %}](figure:your_point)

## Cần nộp

- $m$: {{ dim }} thành phần của nó, toạ độ thứ nhất ở trên cùng.
- ${{ X_name }}'$: {{ dim }} toạ độ của nó, toạ độ thứ nhất ở trên cùng.

{% if mode == "forward" -%}
<!-- hints -->
Nhìn lại phép tách $v = p + r$ của bạn. Đi từ $v$ sang ảnh đối xứng của nó thì mỗi phần trong hai phần ấy thay đổi ra sao?

<!-- hint -->
Với $Q'$: chân đường vuông góc hạ từ $Q$ nằm chính giữa $Q$ và $Q'$. Bạn đã biết chân này từ câu khoảng cách: nó là $A$ cộng với cái bóng của $Q - A$ trên đường thẳng.
<!-- /hints -->
{%- else -%}
<!-- hints -->
Nhìn lại phép tách $v = p + r$ của bạn. Đi từ $v$ sang ảnh đối xứng của nó thì mỗi phần trong hai phần ấy thay đổi ra sao?

<!-- hint -->
Với $R'$: đường thẳng không đi qua gốc toạ độ, nhưng nó đi qua $A$. Đo mọi thứ từ $A$ thì đây lại là câu lấy đối xứng đầu tiên, với các vectơ khác. Cuối cùng, nhớ cộng $A$ trở lại.
<!-- /hints -->
{%- endif %}
