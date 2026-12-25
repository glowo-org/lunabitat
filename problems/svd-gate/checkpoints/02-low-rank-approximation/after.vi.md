## Đưa mọi gradient về một đường thẳng

Ma trận hạng (rank) 1 gần nhất là lớp (layer) thứ nhất của phân tích trị kỳ dị (singular value decomposition), $A_1 = \sigma_1\,u_1 v_1^\top$. Vì $\sigma_1 u_1$ là $A\,v_1$, nó là một cột nhân với một hàng:

$$
A_1 = (A\,v_1)\,v_1^\top = \frac{1}{ {{ k2.n }} } {{ k2.Aw | tex }} {{ k2.w1_row | tex }} = {{ k2.A1 | tex }}
$$

![Ba gradient của bạn, vẽ từ cùng một điểm, mỗi gradient mang số của điểm ảnh của nó. Mỗi chấm xanh dương là cái bóng của một gradient trên đường thẳng của $v_1$. Đường cam vuông góc với đường thẳng đó.](figure:read_best)

Hàng $i$ của $A_1$ là một chấm xanh dương: cái bóng của gradient $i$ trên đường thẳng của $v_1$. Vậy $A_1$ là một cửa sổ nằm trên một cạnh (edge), với mọi gradient dọc theo $v_1$.

**Vì sao là đường thẳng này?** Khi đưa các gradient về một đường thẳng, ta mất đi các đoạn nét đứt. Theo định lý Pythagoras, bình phương độ dài của một gradient bằng bình phương của cái bóng cộng với bình phương của đoạn nét đứt. Vậy đường thẳng mất ít nhất là đường thẳng giữ lại nhiều nhất. Dọc theo $v_1$, bình phương của ba cái bóng cộng lại bằng $\sigma_1^2 = {{ k1.l1 }}$, và không đường thẳng nào khác cho tổng lớn hơn.

![Cửa sổ của bạn là cạnh gần nó nhất cộng với phần còn lại: một cạnh thứ hai, vuông góc với cạnh thứ nhất.](figure:layers)

Phần còn lại là lớp thứ hai:

$$
A - A_1 = {{ k2.rest | tex }} = \sigma_2\,u_2 v_2^\top
$$

Sáu bình phương của nó cộng lại bằng ${{ k2.rest_sum }}$, tức là $\sigma_2^2$. **Khoảng cách chính là trị kỳ dị (singular value) mà bạn bỏ đi:** $\lVert A - A_1 \rVert_F = \sigma_2 = {{ k1.s2 }}$.

Còn sáu bình phương của chính $A$ cộng lại bằng $\sigma_1^2 + \sigma_2^2 = {{ k2.total }}$. Vậy cạnh này giữ lại

$$
\frac{\lVert A_1 \rVert_F^2}{\lVert A \rVert_F^2} = \frac{\sigma_1^2}{\sigma_1^2 + \sigma_2^2} = \frac{ {{ k1.l1 }} }{ {{ k2.total }} }{% if k2.kept_reduced %} = {{ k2.kept }}{% endif %}
$$

của cửa sổ, {% if not k2.percent_exact %}khoảng{% else %}tức{% endif %} ${{ k2.percent }}\%$. Một cửa sổ gần như nằm trên một cạnh thì giữ lại gần như tất cả.

Lỗi hay gặp ở đây là đưa $A\,v_1$ về vectơ đơn vị rồi để nguyên như vậy. Vectơ đó là $u_1$, và $u_1 v_1^\top$ là một cạnh đúng hướng, nhưng có độ lớn 1, còn cạnh của bạn có độ lớn $\sigma_1 = {{ k1.s1 }}$: mọi phần tử đều nhỏ đi $\sigma_1$ lần. Độ dài của $A\,v_1$ phải được giữ lại trong lớp.

Nếu checkpoint này khó hơn mức đáng lẽ, bài luyện tập dành cho nó là *A Few Layers Are Enough*.

## Tiếp theo

Một khung hình mới đến, và cửa sổ phải cho biết nó đã dời đi thế nào.
