## Phép quay thứ hai làm quay phần tịnh tiến thứ nhất

Hãy theo một điểm $X$ qua phép dời hình 1, rồi phép dời hình 2. Phép thứ nhất đưa nó tới $R_1 X + t_1$. Phép thứ hai nhận cả điểm đó, kể cả phần đã dịch:

$$
R_2\,(R_1 X + t_1) + t_2 = R_2 R_1\,X + (R_2\,t_1 + t_2)
$$

Đó là một phép quay và một phần tịnh tiến, nên hai phép dời hình nối tiếp nhau tạo thành một phép dời hình. Tích của hai ma trận cũng nói như vậy. Bạn có thể nhân các khối của chúng như nhân những con số, hàng nhân cột, miễn là giữ đúng thứ tự các thừa số:

$$
\begin{bmatrix} R_2 & t_2 \\ 0 & 1 \end{bmatrix} \begin{bmatrix} R_1 & t_1 \\ 0 & 1 \end{bmatrix} = \begin{bmatrix} R_2 R_1 & R_2\,t_1 + t_2 \\ 0 & 1 \end{bmatrix}
$$

## Hai phép dời hình của bạn

{% if chain.stated3 == "words" -%}
Điểm của bạn được dời trước tiên bằng ${{ chain.first3 }}$, nên ${{ chain.first3 }}$ đứng bên phải: $M = {{ chain.last3 }}{{ chain.first3 }}$.
{%- else -%}
Dòng đầu của chương trình tác động trước, nên phép dời hình của nó đứng bên phải: $M = {{ chain.last3 }}{{ chain.first3 }}$.
{%- endif %}

$$
R = R_{{ chain.last3 }}\,R_{{ chain.first3 }} = {{ chain.show.R_last3 | tex }} {{ chain.show.R_first3 | tex }} = {{ chain.show.R3 | tex }}
$$

$$
t = R_{{ chain.last3 }}\,t_{{ chain.first3 }} + t_{{ chain.last3 }} = {{ chain.show.turned3 | tex }} + {{ chain.show.t_last3 | tex }} = {{ chain.show.t3 | tex }}
$$

![$t_{{ chain.first3 }}$ (mờ, nét đứt) được $R_{{ chain.last3 }}$ quay đi, rồi cộng thêm $t_{{ chain.last3 }}$: gộp lại thành $t$ (màu xanh lục).](figure:translation)

Lỗi hay gặp là chỉ lấy tổng $t_A + t_B = ({{ chain.show.t_sum | join(", ") }})$. Làm vậy là quên rằng khi $R_{{ chain.last3 }}$ đến, $t_{{ chain.first3 }}$ đã là một phần vị trí của điểm, nên nó quay cùng với điểm.

Theo thứ tự ngược lại, ${{ chain.first3 }}{{ chain.last3 }}$, cả hai khối đều sẽ khác. Trong mặt phẳng, hai phép quay quanh gốc toạ độ đổi chỗ được cho nhau; trong không gian thì thường là không.

## Tiếp theo

Giờ hãy đưa một điểm qua cùng hai phép dời hình đó.
