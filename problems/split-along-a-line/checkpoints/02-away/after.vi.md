## Phần còn lại là một khoảng cách

Phần còn lại của bạn là

$$
r = v - p = {{ rest | tex }}
$$

![$v$ của bạn, cái bóng $p$ và phần còn lại $r$. Các điểm rỗng là hai điểm khác của đường thẳng: đường đi từ mỗi điểm đó tới đầu mút của $v$ (nét đứt) dài hơn $r$.{% if dim == 3 %} Đây là mặt phẳng chứa $v$ và $d$.{% endif %}](figure:nearest)

$r$ là phần của $v$ vuông góc với đường thẳng dọc theo $d$, và độ dài của nó có ý nghĩa. Đó là khoảng cách từ đầu mút của $v$ tới đường thẳng.

Hãy nhìn các đoạn nét đứt. Từ bất kỳ điểm nào khác của đường thẳng, đường đi tới đầu mút của $v$ bằng $r$ cộng thêm một bước dọc đường thẳng. Bước đó vuông góc với $r$, nên theo định lý Pythagoras nó chỉ có thể làm đường đi dài thêm. Vậy đầu mút của $p$ là điểm gần nhất của đường thẳng, và $\lVert r \rVert$ là khoảng cách.

Cùng góc vuông đó cũng tách các độ dài:

$$
\lVert v \rVert^2 = \lVert p \rVert^2 + \lVert r \rVert^2, \qquad \text{ở đây} \quad {{ vv }} = {{ pp_tex }} + {{ rr_tex }}
$$

## Một đường thẳng không đi qua gốc toạ độ

Dời mọi thứ theo $-A$, và đường thẳng lại đi qua gốc toạ độ. Hướng của nó là $e = B - A = {{ e | tex }}$, và điểm trở thành $w = Q - A$.

{% if mode == "forward" -%}
Với số liệu của bạn, $w = {{ w | tex }}$, $w \cdot e = {{ we }}$ và $e \cdot e = {{ ee }}$. Bây giờ lại là checkpoint 1. Bóng của $w$ trên $e$ dẫn từ $A$ tới chân $F$, và phần còn lại dẫn từ $F$ tới $Q$:

$$
F = A + \frac{w \cdot e}{e \cdot e}\, e = ({{ foot_Q | join(', ') }}), \qquad \text{khoảng cách} = \Bigl\lVert\, w - \frac{w \cdot e}{e \cdot e}\, e \,\Bigr\rVert
$$

![Đường thẳng qua $A$ và $B$, và $Q$. Bóng của $w = Q - A$ trên đường thẳng (tím) dẫn từ $A$ tới chân $F$; phần còn lại (xanh lá) dẫn từ $F$ tới $Q$, và độ dài của nó là khoảng cách.{% if dim == 3 %} Đây là mặt phẳng chứa đường thẳng và $Q$.{% endif %}{% if close_Q %} $Q$ rất gần đường thẳng, nên phần bên phải phóng to $F$ và $Q$.{% endif %}](figure:point_line)

Khi bạn chỉ cần khoảng cách, định lý Pythagoras giúp bỏ qua phép trừ:

$$
\text{khoảng cách}^2 = \lVert w \rVert^2 - \frac{(w \cdot e)^2}{e \cdot e} = {{ ww }} - {{ along2_tex }} = {{ dist2_tex }}, \qquad \text{khoảng cách} = {{ dist_tex }}
$$

Một lượt làm bài khác có thể hỏi ngược lại: cho biết chân đường vuông góc, nhưng không cho một toạ độ của $Q$.
{%- else -%}
Lượt làm bài của bạn hỏi ngược lại. Vì chân đường vuông góc đã được cho, phép tách đã có sẵn: $Q - F$ là phần còn lại, và phần còn lại vuông góc với đường thẳng. Điều đó cho một phương trình cho đúng một toạ độ bị mất:

$$
(Q - F) \cdot e = 0 \quad\Longrightarrow\quad t = {{ t }}, \qquad Q - F = {{ n | tex }}
$$

![Đường thẳng qua $A$ và $B$, chân $F$, và $Q$ với $t = {{ t }}$. $Q - F$ (xanh lá) vuông góc với đường thẳng, và độ dài của nó là khoảng cách.{% if dim == 3 %} Đây là mặt phẳng chứa đường thẳng và $Q$.{% endif %}{% if close_Q %} $Q$ rất gần đường thẳng, nên phần bên phải phóng to $F$ và $Q$.{% endif %}](figure:point_line)

Khoảng cách là độ dài của $Q - F$: bình phương của nó là $\lVert Q - F \rVert^2 = {{ nn }}$, nên khoảng cách bằng ${{ dist_tex }}$. Không cần chiếu gì cả.

Khi chân đường vuông góc không được cho, phép chiếu sẽ tìm ra nó. Bóng của $w$ trên $e$ dẫn từ $A$ tới chân:

$$
F = A + \frac{w \cdot e}{e \cdot e}\, e
$$

Ở đây $w \cdot e = {{ we }}$ và $e \cdot e = {{ ee }}$, và chúng dẫn tới đúng điểm $F$ bạn đã được cho.
{%- endif %}

<!-- page -->

## Phép thử điểm trong

![Một phép khớp đường thẳng với số liệu riêng. Dải tô màu rộng bằng ngưỡng (threshold) về mỗi phía của đường thẳng. Các điểm bên trong dải (tô đặc) là điểm trong (inlier), các điểm còn lại (rỗng) là điểm ngoại lai (outlier). Mỗi đoạn nét đứt màu xanh lá là một phần dư.](figure:ransac_band)

Khoảng cách từ một điểm tới một đường thẳng được gọi là **phần dư** (residual) của điểm đó. RANSAC khớp một đường thẳng như sau: nó vẽ một đường thẳng qua hai điểm chọn ngẫu nhiên, rồi đếm các điểm có phần dư nhỏ hơn một ngưỡng. Nó làm việc này nhiều lần và giữ lại đường thẳng có nhiều điểm trong nhất. Vậy một phép khớp đường thẳng bền vững (robust) phần lớn chỉ là phép tính này.

Trong 2D, người ta thường làm từ phía bên kia, với pháp tuyến của đường thẳng. Một đường thẳng $ax + by + c = 0$ với $a^2 + b^2 = 1$ có pháp tuyến đơn vị $n = (a, b)$. Khoảng cách từ $Q$ tới nó là độ dài bóng của $Q - A$ trên $n$, với $A$ là một điểm bất kỳ của đường thẳng:

$$
\lvert n \cdot Q + c \rvert = \lvert n \cdot (Q - A) \rvert
$$

![Cùng một khoảng cách, đọc theo hai cách. Tách $Q - A$ dọc theo đường thẳng, thì phần còn lại (xanh lá, từ $F$ tới $Q$) là khoảng cách. Tách nó dọc theo pháp tuyến $n$, thì cái bóng (xanh lá, từ $A$) dài đúng bằng thế.](figure:normal_view)

Bạn có thể tách dọc theo đường thẳng và giữ phần còn lại, hoặc tách dọc theo pháp tuyến và giữ cái bóng. Đó là cùng một phép tách, nhìn từ hai phía.

## Tiếp theo

Bây giờ bạn đã có cả hai phần, của vectơ và của điểm. Phép tách còn cho thêm một thứ nữa: ảnh đối xứng của một điểm, ở phía bên kia đường thẳng.
