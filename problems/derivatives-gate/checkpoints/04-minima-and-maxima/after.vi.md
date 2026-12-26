## Ở thung lũng, hoặc ở một đầu

Ở thung lũng và trên ngọn đồi, độ dốc (slope) bằng 0. Số ${{ D }}$ dưới dấu gạch giữ nguyên, nên tử số phải bằng 0. Đó là một phương trình bậc hai:

$$
L'(w) = {{ four.slope }} = 0 \quad\Longrightarrow\quad w = {{ four.formula }}
$$

Vậy hai chỗ đó là $w = {{ four.roots[0] }}$ và $w = {{ four.roots[1] }}$.

{% if four.valley_right -%}
Giữa hai chỗ này độ dốc âm, còn ở bên ngoài nó dương. Vậy tại $w = {{ four.valley }}$ mất mát (loss) thôi giảm: đó là thung lũng. Ngọn đồi nằm tại $w = {{ four.hump }}$.
{%- else -%}
Giữa hai chỗ này độ dốc dương, còn ở bên ngoài nó âm. Vậy tại $w = {{ four.valley }}$ mất mát (loss) thôi giảm: đó là thung lũng. Ngọn đồi nằm tại $w = {{ four.hump }}$.
{%- endif %}

Mất mát thấp nhất của một khoảng nằm ở thung lũng, hoặc ở một trong hai đầu của khoảng đó:

$$
\begin{array}{r|ccc} & \text{đầu dưới} & \text{thung lũng} & \text{đầu trên} \\ \hline \text{khoảng hẹp} & {{ four.narrow[0] }} & \mathbf{ {{- four.in_valley -}} } & {{ four.narrow[1] }} \\ \text{khoảng rộng} & {% if four.low_end %}\mathbf{ {{- four.wide[0] -}} }{% else %}{{ four.wide[0] }}{% endif %} & {{ four.in_valley }} & {% if four.low_end %}{{ four.wide[1] }}{% else %}\mathbf{ {{- four.wide[1] -}} }{% endif %} \end{array}
$$

![Mất mát trên khoảng rộng. Xanh lá: thung lũng, ngọn đồi, và mất mát thấp nhất của mỗi khoảng. Cam: chỗ trọng số của bạn đang đứng.](figure:whole_curve)

Vậy khoảng rộng cũng đáng giá: nó đưa mất mát từ ${{ four.in_valley }}$ xuống ${{ four.lowest }}$. Nhưng nếu huấn luyện bằng những bước nhỏ thì không tìm ra chỗ đó. Việc huấn luyện bắt đầu tại $w = {{ w0 }}$ và đi xuống dốc, nên nó kết thúc ở thung lũng. Ngọn đồi nằm giữa thung lũng và đầu tốt hơn.

Lỗi hay gặp ở đây là làm giống như việc huấn luyện, và dừng lại ở thung lũng. Ở đó độ dốc bằng 0, và mọi mất mát ở gần đều cao hơn. Nhưng điều này không nói gì về một đầu nằm ở xa.

Nếu checkpoint này khó hơn mức đáng lẽ, bài luyện tập dành cho nó là *When to Stop*.

## Tiếp theo

Vẫn đường cong đó, và một bước huấn luyện trên nó.
