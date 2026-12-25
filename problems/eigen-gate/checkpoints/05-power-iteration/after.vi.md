## Hai phép nhân, một thương

$$
z_1 = M z_0 = {{ sh.z1 | tex }} \qquad z_2 = M z_1 = {{ sh.z2 | tex }}{% if sh.factor > 1 %} = {{ sh.factor }} {{ sh.short_x | tex }}{% endif %}
$$

{% if sh.factor > 1 %}Chỉ hướng là quan trọng, nên hãy tính tiếp với vectơ ngắn $({{ sh.short_x | join(', ') }})$. $M$ đưa nó{% else %}$M$ đưa $z_2${% endif %} tới $({{ sh.image | join(', ') }})$, và

$$
r(z_2) = \frac{z_2 \cdot M z_2}{z_2 \cdot z_2} = \frac{ {{ sh.top_sum }} }{ {{ sh.bottom_sum }} } = {% if sh.rq_whole %}{{ sh.rq }}{% else %}\frac{ {{ sh.top }} }{ {{ sh.bottom }} } \approx {{ sh.rq_decimal }}{% endif %}
$$

Checkpoint 3 đã cho trị riêng (eigenvalue) lớn nhất của $M$ một cách chính xác: $\lambda_1 = {{ sh.t1 }}$. Sau hai phép nhân, thương thấp hơn nó ${{ sh.gap }}$, và mỗi phép nhân tiếp theo lại đưa thương đến gần nó hơn.

Vì sao? $z_0$ của bạn là một tổ hợp của hai vectơ riêng (eigenvector) $q_1$ và $q_2$ của $M$. Mỗi lần nhân với $M$, phần dọc theo $q_1$ được nhân với $\lambda_1 = {{ sh.t1 }}$ và phần dọc theo $q_2$ được nhân với $\lambda_2 = {{ sh.t2 }}$. Vậy so với phần thứ nhất, phần thứ hai nhỏ dần, theo hệ số $\lambda_2 / \lambda_1 \approx {{ sh.ratio }}$ sau mỗi phép nhân, và vectơ quay dần về phía đường thẳng của $q_1$:

![$z_0$, $z_1$ và $z_2$ của bạn, mỗi vectơ được vẽ với độ dài 1. Chúng quay dần về phía đường thẳng của $q_1$ (nét đứt).](figure:closing_in)

Với một vectơ riêng, thương bằng đúng trị riêng của nó, và với một vectơ gần vectơ riêng thì thương gần trị riêng đó. Đây là **phép lặp luỹ thừa (power iteration)**. Nó chỉ cần các phép nhân với $M$, nên nó dùng được cho cả những ma trận quá lớn, không thể giải bằng tay.

Lỗi hay gặp ở đây là dừng lại ở $z_2 \cdot M z_2$ mà không chia. Với $z_2$ ở trên, số đó là ${{ sh.undivided }}${% if sh.factor > 1 %}, và với vectơ ngắn thì là ${{ sh.undivided_short }}${% endif %}: nó tăng theo độ dài của vectơ. Chia cho $z_2 \cdot z_2$ thì độ dài không còn ảnh hưởng nữa, và kết quả chỉ phụ thuộc vào hướng.

Nếu checkpoint này khó hơn mức đáng lẽ, bài luyện tập dành cho nó là *Again and Again*, với checkpoint cuối làm đúng các bước này.

## Đã xong khối này

Khi bài kiểm tra này được chấp nhận, bạn đã hoàn thành khối *Eigenvalues and eigenvectors*.

Khối tiếp theo là *The singular value decomposition*, tức phân tích trị kỳ dị, bắt đầu với bài *Turn, Stretch, Turn*. Phép biến dạng (warp) $W$ của bạn không đối xứng, nên hai hướng mà nó giữ nguyên không vuông góc với nhau. Khối tiếp theo cho thấy ma trận nào, đối xứng (symmetric) hay không, cũng có hai hướng vuông góc với nhau mà sau khi qua ma trận vẫn vuông góc với nhau. Bạn tìm ra chúng nhờ một ma trận đối xứng, nên mọi điều bạn đã làm với $M$ sẽ trở lại.
