## Hai phần của một độ dốc

![Ba đường cong đi qua điểm số của bạn tại $w = {{ w0 }}$. Cam: chỉ tử số thay đổi. Tím: chỉ độ dài thay đổi. Xanh dương: chính điểm số.](figure:two_parts)

Tại $w = {{ w0 }}$, tử số là $T = {{ two.sum }} = {{ two.top }}$, và độ dài là $r = {{ two.length }}$.

**Chỉ tử số.** Nó thay đổi $x_1$ mỗi khi $w$ tăng 1, và nó được chia cho một độ dài đứng yên:

$$
\frac{x_1}{r} = \frac{ {{- x1 -}} }{ {{- two.length -}} } = {{ two.one }}
$$

**Chỉ độ dài.** Nghịch đảo của độ dài là một luỹ thừa có một biểu thức ở bên trong, $(w^2 + m^2)^{-1/2}$. Luỹ thừa cho $-\frac{1}{2}(w^2 + m^2)^{-3/2}$, tức là $-\frac{1}{2r^3}$. Biểu thức bên trong cho $2w$. Hãy nhân chúng với nhau, và tử số $T$ đứng ở phía trước:

$$
T \cdot \left(-\frac{1}{2r^3}\right) \cdot 2w = -\frac{T\,w}{r^3} = -\frac{ {{- two.top_par }} \cdot {{ two.w_par -}} }{ {{- two.length -}} ^3} = {{ two.two }}
$$

Cả hai xảy ra cùng lúc, nên độ dốc (slope) của điểm số (score) là tổng của chúng, ${{ two.whole }}$. {% if two.kind == "part" -%}
Hai phần trái dấu: độ dài lấy lại một phần tác động của tử số.
{%- elif two.kind == "more" -%}
Hai phần trái dấu, và ở đây độ dài lấy lại còn nhiều hơn tác động của tử số.
{%- else -%}
Ở đây hai phần cùng dấu, nên độ dài góp thêm vào tác động của tử số.
{%- endif %}

Lỗi hay gặp ở đây là quên biểu thức bên trong căn. Thiếu độ dốc $2w$ của nó, phần thứ hai ra $-\frac{T}{2r^3}{{ two.slip }}$.

Nếu checkpoint này khó hơn mức đáng lẽ, bài luyện tập dành cho nó là *What One Pixel Costs*.

## Tiếp theo

Một trọng số (weight) trong một điểm số đơn giản hơn, và một xác suất chưa ở mức cần đạt.
