## Lớp thứ nhất bỏ lại gì

Mảnh ảnh (patch) của bạn có hai hàng, nên $A A^\top$ là ma trận nhỏ, và bạn làm việc với nó. Các trị riêng (eigenvalue) của nó là $\sigma_1^2$ và $\sigma_2^2$:

$$
A A^\top = {{ two.G | tex }}, \qquad \lambda^2 - {{ two.tr }}\,\lambda + {{ two.det }} = 0, \qquad \sigma_1^2 = {{ two.lam1 }}, \quad \sigma_2^2 = {{ two.lam2 }}
$$

Vectơ riêng (eigenvector) ứng với ${{ two.lam1 }}$ là $({{ two.x }}, {{ two.y }})$, nên $u_1 = ({{ two.x }}, {{ two.y }}) / \sqrt{ {{ two.n }} }$. Bạn không cần đến $v_1$: vì $A^\top u_1 = \sigma_1 v_1$, hàng $\sigma_1 v_1^\top$ chính là $u_1^\top A$. Vậy lớp (layer) này là một cột nhân một hàng:

$$
A_1 = u_1\,(u_1^\top A) = \frac{1}{ {{ two.n }} } \begin{bmatrix} {{ two.x }} \\ {{ two.y }} \end{bmatrix} \begin{bmatrix} {{ two.row | join(' & ') }} \end{bmatrix} = {{ two.A1 | tex }}
$$

![Lớp thứ nhất, cộng với phần nó bỏ lại, thì được mảnh ảnh của bạn. Ở bảng giữa, ô sáng là dương, ô tối hơn là âm, và ô có màu ở khoảng giữa là 0.](figure:layer_and_rest)

Phần nó bỏ lại là lớp thứ hai, $A - A_1 = \sigma_2\,u_2 v_2^\top$. Bình phương sáu phần tử của phần này rồi cộng lại: tổng là ${{ two.lam2 }}$, đúng bằng $\sigma_2^2$.

**Khoảng cách chính là trị kỳ dị (singular value) mà bạn bỏ đi**, nên bình phương của nó là:

$$
\lVert A - A_1 \rVert_F^2 = \sigma_2^2 = {{ two.lam2 }}
$$

Tương tự, $\lVert A_1 \rVert_F^2 = \sigma_1^2$, và bình phương của sáu điểm ảnh cộng lại bằng $\sigma_1^2 + \sigma_2^2 = {{ two.total }}$. Vậy lớp thứ nhất giữ lại $\frac{ {{ two.lam1 }} }{ {{ two.total }} }{% if two.kept_reduced %} = {{ two.kept }}{% endif %}$ của mảnh ảnh, khoảng ${{ two.percent }}\%$.

## Vì sao không lớp nào gần hơn

![Các cột $a_1$, $a_2$, $a_3$ của mảnh ảnh, vẽ thành điểm: điểm ảnh trên theo chiều sang phải, điểm ảnh dưới theo chiều đi lên. Cái bóng của chúng (tím) trên đường thẳng của $u_1$ (xanh dương) là các cột của $A_1$. Mỗi đoạn xanh lá là phần còn lại của một cột.](figure:columns_on_a_line)

Hãy nhìn ba cột của mảnh ảnh như ba điểm của mặt phẳng. Trong một mảnh ảnh chỉ gồm một lớp, mọi cột đều là bội của cùng một cột, nên các điểm của nó nằm trên một đường thẳng đi qua gốc toạ độ.

Hãy chọn một đường thẳng như vậy, với vectơ đơn vị $x$. Điểm của đường thẳng gần cột $a_j$ nhất là cái bóng của cột đó, như trong *Along the Line and Away from It*, và theo định lý Pythagoras, bình phương độ lệch là $\lVert a_j \rVert^2 - (x \cdot a_j)^2$. Cộng cả ba cột lại:

$$
\text{bình phương khoảng cách} = \lVert A \rVert_F^2 - \lVert A^\top x \rVert^2
$$

Vậy đường thẳng tốt nhất là đường có vectơ đơn vị được $A^\top$ kéo giãn nhiều nhất. Không vectơ đơn vị nào bị kéo giãn quá $\sigma_1$ ($A^\top$ có cùng các trị kỳ dị với $A$), và $u_1$ được kéo giãn đúng bằng số đó. Bình phương khoảng cách không thể nhỏ hơn $\lVert A \rVert_F^2 - \sigma_1^2 = \sigma_2^2$, và lớp thứ nhất đạt đúng giá trị này. Đây là định lý Eckart–Young.

## Lỗi hay gặp

Lỗi hay gặp là dựng lớp như ở bước trước, từ một hàng và một cột của chính mảnh ảnh: chẳng hạn hàng và cột mạnh nhất, hàng {{ two.slip_row }} và cột {{ two.slip_col }}, chia cho điểm ảnh ở chỗ chúng cắt nhau. Đó là một lớp, nhưng không phải lớp gần nhất. Bình phương khoảng cách từ nó tới mảnh ảnh của bạn là ${{ two.slip_err }}${% if not two.slip_whole %}, khoảng ${{ two.slip_err_dec }}${% endif %}, chứ không phải ${{ two.lam2 }}$.

## Tiếp theo

Mảnh ảnh có nhiều hàng hơn thì có nhiều lớp hơn, và khi đó bạn có thể giữ lại nhiều hơn một lớp.
