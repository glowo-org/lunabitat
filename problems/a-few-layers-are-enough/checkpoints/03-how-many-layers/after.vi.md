## Mỗi lớp bỏ đi cộng thêm $\sigma^2$ của nó

Trước hết là điểm ảnh. Ở hàng {{ stack.at[0] }}, cột {{ stack.at[1] }}, mẫu (pattern) $u_1 v_1^\top$ có phần tử $\tfrac12 \cdot \tfrac12$, còn $u_2 v_2^\top$ có $\left({{ "-" if three.u2 < 0 else "" }}\tfrac12\right) \cdot \left({{ "-" if three.v2 < 0 else "" }}\tfrac12\right)$:

$$
\tfrac14 \cdot {{ stack.sigma[0] }} {{ three.sign2 }} \tfrac14 \cdot {{ stack.sigma[1] }} = {{ three.pixel }}
$$

Mảnh ảnh (patch) của bạn có ${{ three.whole }}$ ở chỗ đó: hai lớp (layer) yếu bù vào phần chênh lệch.

![Bốn lớp của bạn, lớp mạnh nhất đứng đầu, tô theo cùng một thang: xám vừa là 0, ô sáng hơn là dương, ô tối hơn là âm. Phần tử càng xa 0 thì ô càng sáng hoặc càng tối.](figure:four_layers)

Bây giờ đến các khoảng cách. Một mẫu $u_i v_i^\top$ là bảng gồm mười sáu phần tử, mỗi phần tử là $\tfrac14$ hoặc $-\tfrac14$, nên độ dài của nó là 1. Hai mẫu khác nhau thì vuông góc với nhau: nhân chúng theo từng điểm ảnh rồi cộng lại, tổng là $(u_i \cdot u_j)(v_i \cdot v_j) = 0$.

Vậy bốn mẫu là một cơ sở trực chuẩn (orthonormal basis), giống như bốn mẫu trong *The Transpose Leads Back*. Ở bài đó, bốn mẫu là như nhau với mọi mảnh ảnh. Ở đây chúng là của riêng mảnh ảnh của bạn: mảnh ảnh khác có $u_i$ và $v_i$ khác. Các trị kỳ dị (singular value) là toạ độ của mảnh ảnh trong cơ sở này. Phần bạn bỏ đi có các toạ độ $\sigma_{k+1}, \dots, \sigma_4$, và định lý Pythagoras cho độ dài của nó:

$$
\lVert A - A_k \rVert_F = \sqrt{\sigma_{k+1}^2 + \dots + \sigma_4^2}
$$

$$
\begin{aligned} \lVert A - A_1 \rVert_F &= \sqrt{ {{ stack.sigma[1] }}^2 + {{ stack.sigma[2] }}^2 + {{ stack.sigma[3] }}^2 } = {{ three.errs[0] }}{% if three.rooted[0] %} \approx {{ three.decimals[0] }}{% endif %} \\ \lVert A - A_2 \rVert_F &= \sqrt{ {{ stack.sigma[2] }}^2 + {{ stack.sigma[3] }}^2 } = {{ three.errs[1] }}{% if three.rooted[1] %} \approx {{ three.decimals[1] }}{% endif %} \\ \lVert A - A_3 \rVert_F &= {{ three.errs[2] }} \end{aligned}
$$

Lỗi hay gặp là cộng thẳng các trị kỳ dị, ${{ stack.sigma[1] }} + {{ stack.sigma[2] }} + {{ stack.sigma[3] }} = {{ three.added }}$ cho khoảng cách thứ nhất. Với những độ dài vuông góc với nhau, phải cộng các bình phương.

![Hình gồm một, hai và ba lớp, và mảnh ảnh của bạn.](figure:closer_and_closer)

Vậy bao nhiêu lớp là đủ? Đo như ở bước trước, một lớp giữ lại khoảng ${{ three.keeps1 }}\%$ mảnh ảnh của bạn, và hai lớp giữ lại khoảng ${{ three.keeps2 }}\%$.

$A_k$ có hạng (rank) $k$, và không ma trận nào có hạng $k$ gần $A$ hơn. Nó được gọi là **xấp xỉ hạng thấp (low-rank approximation)** của $A$.

Mảnh ảnh nhỏ thế này thì chưa tiết kiệm được gì: một lớp tốn $4 + 4 = 8$ con số, nên hai lớp đã tốn bằng 16 điểm ảnh. Với mảnh ảnh 64×64, mười lớp tốn 1280 con số, thay vì 4096.

## Tiếp theo

Kernel của một bộ lọc (filter), tức bảng trọng số của nó, cũng cắt bớt được theo cách này. Ở bước cuối, bạn chỉ giữ một lớp của một kernel.
