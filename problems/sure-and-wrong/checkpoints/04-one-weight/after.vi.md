## Dự đoán trừ đích

Trước hết, mỗi điểm số (score) bị kéo mạnh đến đâu? Với ảnh có chim, độ dốc (slope) của log-loss tính theo điểm số là $-(1 - p) = p - 1$. Với ảnh không có chim, nó là $\frac{1}{1 - p} \cdot p\,(1 - p) = p$. Gọi câu trả lời đúng là **đích (target)** $y$: 1 khi có chim, 0 khi không. Khi đó cả hai là cùng một công thức:

$$
p - y
$$

Nó chỉ gần 0 khi câu trả lời đúng và mạng chắc chắn. Với hai ảnh của bạn, nó là

$$
{{ show.q }} - {{ show.y }} = {{ show.lg_tex }} \qquad\qquad {{ show.q4 }} - {{ show.y4 }} = {{ show.lg4_tex }}
$$

## Nhân với đặc trưng

Trọng số (weight) là thêm một mắt xích của chuỗi. Độ dốc của $w \cdot x$ tính theo $w$ là $x$, còn các số hạng khác không thay đổi. Vậy bạn nhân thêm một lần nữa, với đặc trưng (feature) của bức ảnh, và độ dốc tính theo $w$ là $(p - y) \cdot x$:

$$
\begin{aligned} \text{ảnh thứ nhất:} \quad & {{ show.lg_tex }} \cdot {{ show.x_tex }} = {{ show.lw }} \\[0.6em] \text{ảnh thứ hai:} \quad & {{ show.lg4_tex }} \cdot {{ show.x2_tex }} = {{ show.lw2 }} \end{aligned}
$$

![Đường đi ngược qua lớp cuối. Tím: độ dốc của log-loss tính theo điểm số. Xanh lá: tính theo trọng số $w$.](figure:way_back)

{% if show.w_up %}Độ dốc thứ nhất âm: mất mát (loss) của ảnh này giảm khi $w$ tăng, nên nó đòi một $w$ lớn hơn.{% else %}Độ dốc thứ nhất dương: mất mát (loss) của ảnh này giảm khi $w$ giảm, nên nó đòi một $w$ nhỏ hơn.{% endif %} Ảnh thứ hai {% if show.same_way %}cũng {% endif %}đòi một $w$ {% if show.w2_up %}lớn{% else %}nhỏ{% endif %} hơn.

Lỗi hay gặp là dừng lại ở $p - y$ và quên đặc trưng. Nhưng khi $w$ tăng 1, điểm số của ảnh thứ nhất thay đổi ${{ show.x }}$, không phải 1.

*A Hidden Layer by Hand* bắt đầu từ chính hiệu $p - y$ này, với mỗi lớp cần phân loại một điểm số, và đưa nó ngược qua cả một mạng.

## Tiếp theo

Điểm số càng sai, log-loss càng lên cao. Một chương trình theo được nó đến đâu?
