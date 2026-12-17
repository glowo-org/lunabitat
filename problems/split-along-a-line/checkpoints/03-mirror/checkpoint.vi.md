---
title: Phía bên kia
label_m: "Ảnh đối xứng $m$ của $v = {{ v | tex }}$ qua đường thẳng đi qua gốc toạ độ dọc theo $d = {{ d | tex }}$"
label_q: "Ảnh đối xứng ${{ X_name }}'$ của ${{ X_name }} = ({{ X | join(', ') }})$ qua đường thẳng đi qua $A = ({{ A | join(', ') }})$ và $B = ({{ B | join(', ') }})$"
---
## Một tấm gương trên đường thẳng

Đặt một tấm gương lên một đường thẳng. Một điểm và **ảnh đối xứng** (mirror image) của nó nằm trên cùng một đường vuông góc với đường thẳng, ở hai phía đối nhau, và cách đường thẳng một khoảng bằng nhau. Một điểm nằm trên đường thẳng là ảnh của chính nó.{% if dim == 3 %} Trong 3D, đây là phép quay nửa vòng quanh đường thẳng.{% endif %}

![Một điểm (cam) và ảnh đối xứng của nó (xanh mòng két), với số liệu riêng. Đoạn thẳng nối chúng vuông góc với đường thẳng, và đường thẳng cắt nó thành hai nửa bằng nhau.](figure:mirror_idea)

## Vectơ

$$
v = {{ v | tex }} \qquad d = {{ d | tex }}
$$

Đường thẳng là đường đi qua gốc toạ độ dọc theo $d$. Hãy cho ảnh đối xứng $m$ của $v$ qua nó: vectơ có đầu mút là ảnh của đầu mút của $v$.

## Điểm

{% if mode == "forward" -%}
Đường thẳng đi qua $A = ({{ A | join(', ') }})$ và $B = ({{ B | join(', ') }})$, và điểm là $Q = ({{ Q | join(', ') }})$, tất cả như trước. Hãy cho ảnh đối xứng $Q'$ của $Q$ qua đường thẳng này.
{%- else -%}
Đường thẳng vẫn đi qua $A = ({{ A | join(', ') }})$ và $B = ({{ B | join(', ') }})$. Với $Q$ của bạn, chân $F$ đã được cho, nên ảnh của nó tìm ra rất nhanh. Đây là một điểm khác, và bạn không biết gì thêm về nó: $R = ({{ X | join(', ') }})$. Hãy cho ảnh đối xứng $R'$ của $R$ qua đường thẳng này.
{%- endif %}

![$v$ (cam), $d$ (xanh dương) của bạn và đường thẳng dọc theo $d$.{% if dim == 3 %} Các đường nét đứt nối mỗi điểm với sàn, tức mặt phẳng $z = 0$, thẳng phía trên hoặc phía dưới nó.{% endif %}](figure:your_vectors)

![Đường thẳng qua $A$ và $B$, và ${{ X_name }}$.{% if dim == 3 %} Các đường nét đứt nối mỗi điểm với sàn, tức mặt phẳng $z = 0$, thẳng phía trên hoặc phía dưới nó.{% endif %}](figure:your_point)

## Cần nộp

- $m$: {{ dim }} thành phần của nó, toạ độ thứ nhất ở trên cùng.
- ${{ X_name }}'$: {{ dim }} toạ độ của nó, toạ độ thứ nhất ở trên cùng.

## Ghi chú

Hãy nghĩ xem tấm gương thay đổi phần nào của phép tách, và giữ nguyên phần nào.
