## Độ dài của phần còn lại là khoảng cách

Phần còn lại của bạn là

$$
r = v - p = {{ rest | tex }}
$$

![$v$ của bạn, cái bóng $p$ và phần còn lại $r$. Từ hai điểm khác của đường thẳng (rỗng), đường đi tới đầu mút của $v$ (nét đứt) dài hơn $r$.{% if dim == 3 %} Đây là mặt phẳng chứa $v$ và $d$.{% endif %}{% if short_nearest %} Ở đây $p$ rất ngắn: $v$ gần như vuông góc với $d$.{% endif %}](figure:nearest)

Độ dài $\lVert r \rVert$ là khoảng cách từ đầu mút của $v$ tới đường thẳng. Từ bất kỳ điểm nào khác của đường thẳng, đường đi tới đầu mút của $v$ bằng $r$ cộng thêm một bước dọc đường thẳng. Bước đó vuông góc với $r$, nên theo định lý Pythagoras nó chỉ có thể làm đường đi dài thêm.

## Chân đường vuông góc, khi đường thẳng không đi qua gốc toạ độ

{% if mode == "forward" -%}
Dời mọi thứ theo $-A$, và đường thẳng đi qua gốc toạ độ. Hướng của nó là $e = B - A$, và điểm trở thành $w = Q - A$:

$$
e = {{ e | tex }}, \qquad w = {{ w | tex }}, \qquad \frac{w \cdot e}{e \cdot e} = {{ k_tex }}
$$

Bây giờ tách $w$ dọc theo $e$. Cái bóng dẫn từ $A$ tới chân $F$, và phần còn lại dẫn từ $F$ tới $Q$:

$$
F = A + \frac{w \cdot e}{e \cdot e}\, e = ({{ foot_Q | join(', ') }}), \qquad \text{khoảng cách} = \lVert Q - F \rVert = {{ dist_tex }}
$$

![Bóng của $w = Q - A$ trên đường thẳng (tím) dẫn từ $A$ tới chân $F$. Độ dài của phần còn lại (xanh lá) là khoảng cách.{% if dim == 3 %} Đây là mặt phẳng chứa đường thẳng và $Q$.{% endif %}{% if close_Q %} $Q$ rất gần đường thẳng, nên phần bên phải phóng to $F$ và $Q$.{% endif %}](figure:point_line)
{%- else -%}
Chân $F$ đã được cho, nên $Q - F$ chính là phần còn lại. Nó vuông góc với hướng $e = B - A$ của đường thẳng, và điều đó cho ra toạ độ bị mất:

$$
e = {{ e | tex }}, \qquad (Q - F) \cdot e = 0 \quad\Longrightarrow\quad t = {{ t }}
$$

Khoảng cách là $\lVert Q - F \rVert = {{ dist_tex }}$.

![Đường thẳng qua $A$ và $B$, chân $F$, và $Q$ với $t = {{ t }}$. Độ dài của $Q - F$ (xanh lá) là khoảng cách.{% if dim == 3 %} Đây là mặt phẳng chứa đường thẳng và $Q$.{% endif %}{% if close_Q %} $Q$ rất gần đường thẳng, nên phần bên phải phóng to $F$ và $Q$.{% endif %}](figure:point_line)

Khi chân không được cho, hãy dời mọi thứ theo $-A$: đường thẳng đi qua gốc toạ độ, và điểm trở thành $w = Q - A$. Khi đó bóng của $w$ trên $e$ dẫn từ $A$ tới chân:

$$
F = A + \frac{w \cdot e}{e \cdot e}\, e
$$
{%- endif %}

RANSAC gọi khoảng cách này là **phần dư** (residual) của điểm, và giữ lại đường thẳng có số điểm với phần dư dưới một ngưỡng (threshold) là nhiều nhất.

## Tiếp theo

Phép tách còn cho thêm một thứ nữa: ảnh đối xứng của một điểm, ở phía bên kia đường thẳng.
