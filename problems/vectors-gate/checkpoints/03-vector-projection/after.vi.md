## Kết quả cho thấy điều gì

{% set X = side[0] -%}
{% set Y = side[1] -%}
{% set V = height_from -%}
![Tam giác của bạn, trải phẳng, với cạnh nằm dọc theo trang. Từ ${{ X }}$: cạnh $d$ (xanh lam) và mũi tên $w$ tới ${{ V }}$ (cam). Hình chiếu của $w$ lên $d$ (tím) kết thúc ở chân $F$. Phần còn lại của $w$, từ $F$ tới ${{ V }}$ (xanh lục), là đường cao.](figure:height_projection)

Hãy nhìn tam giác từ ${{ X }}$. Cạnh là mũi tên $d = {{ Y }} - {{ X }} = ({{ show.d | join(', ') }})$, và mũi tên tới đỉnh là $w = {{ V }} - {{ X }} = ({{ show.w | join(', ') }})$. Ở đây $w \cdot d = {{ show.wd }}$ và $d \cdot d = {{ show.dd }}$. Chiếu $w$ lên $d$, và bạn đi từ ${{ X }}$ tới chân đường cao:

$$
F = {{ X }} + \frac{w \cdot d}{d \cdot d}\, d = {{ X }} {{ show.step_tex }} = \left({{ show.foot_tex | join(', ') }}\right)
$$

Phần còn lại của $w$ là mũi tên từ $F$ tới ${{ V }}$. Nó gặp đường thẳng theo một góc vuông, và độ dài của nó là đường cao, ${{ show.h_tex }}$.

{% if show.beyond -%}
Số ${{ show.kappa_tex }}$ đứng trước $d$ không nằm giữa $0$ và $1$, nên chân đường cao không nằm trên chính cạnh đó. Nó nằm trên đường thẳng, phía bên kia ${{ show.beyond }}$, và tam giác có một góc tù tại ${{ show.beyond }}$.
{%- else -%}
Số ${{ show.kappa_tex }}$ đứng trước $d$ nằm giữa $0$ và $1$, nên chân đường cao nằm trên chính cạnh đó, giữa ${{ X }}$ và ${{ Y }}$.
{%- endif %}

Có hai lỗi hay gặp ở đây. Lỗi thứ nhất là chia cho độ dài của $d$: hãy chia cho $d \cdot d$, bình phương độ dài của nó. Lỗi thứ hai là dừng lại ở mũi tên: hình chiếu xuất phát từ ${{ X }}$, còn chân đường cao là một điểm, nên hãy cộng thêm ${{ X }}$.

Nếu checkpoint này khó hơn mức đáng lẽ, bài luyện tập dành cho nó là *Along the Line and Away from It*.

## Tiếp theo

Vẫn tam giác đó, lần cuối cùng: nó quay mặt về phía nào, và nó lớn bao nhiêu.
