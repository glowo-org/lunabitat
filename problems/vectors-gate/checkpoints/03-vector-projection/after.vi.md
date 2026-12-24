{% set X = side[0] -%}
{% set Y = side[1] -%}
{% set V = height_from -%}
## Hình chiếu dẫn tới chân đường cao

![Tam giác của bạn, trải phẳng trên trang. Hình chiếu của $w$ (cam) lên $d$ (xanh dương) là mũi tên tím từ ${{ X }}$ tới chân $F$. Phần còn lại của $w$ (xanh lá) là đường cao.](figure:height_projection)

Có hai mũi tên xuất phát từ ${{ X }}$: $d = {{ Y }} - {{ X }} = ({{ show.d | join(', ') }})$ dọc theo cạnh, và $w = {{ V }} - {{ X }} = ({{ show.w | join(', ') }})$ tới đỉnh ${{ V }}$. Ở đây ${w \cdot d} = {{ show.wd }}$ và ${d \cdot d} = {{ show.dd }}$. **Hình chiếu** (projection) của $w$ lên $d$ dẫn từ ${{ X }}$ tới chân đường cao:

$$
F = {{ X }} + \frac{w \cdot d}{d \cdot d}\, d = {{ X }} {{ show.step_tex }} = \left({{ show.foot_tex | join(', ') }}\right)
$$

{% if show.beyond -%}
Số ${{ show.kappa_tex }}$ đứng trước $d$ không nằm giữa $0$ và $1$, nên chân đường cao của bạn nằm ngoài cạnh, ở phía bên kia ${{ show.beyond }}$.

{% endif -%}
Phần còn lại của $w$ là mũi tên từ $F$ tới ${{ V }}$. Nó vuông góc với đường thẳng, và độ dài của nó chính là độ dài đường cao, ${{ show.h_tex }}$.

Lỗi hay gặp ở đây là chia cho độ dài của $d$, tức là ${{ show.base_tex }}$, thay vì chia cho ${d \cdot d} = {{ show.dd }}$. Mũi tên vẫn nằm dọc theo đường thẳng, nhưng lại kết thúc sai chỗ.

Nếu checkpoint này khó hơn mức đáng lẽ, bài luyện tập dành cho nó là *Along the Line and Away from It*.

## Tiếp theo

Vẫn tam giác đó, lần cuối cùng: nó quay mặt về phía nào, và nó lớn bao nhiêu.
