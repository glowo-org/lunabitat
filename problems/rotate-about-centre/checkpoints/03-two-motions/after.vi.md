## Tích, từng khối một

Bạn có thể nhân một ma trận đã chia khối như thể các khối của nó là những con số, hàng nhân cột, miễn là mỗi tích của hai khối giữ các thừa số đúng thứ tự. Lấy một phép dời hình 1 tác động trước và một phép dời hình 2 tác động sau:

$$
\begin{bmatrix} R_2 & t_2 \\ 0 & 1 \end{bmatrix} \begin{bmatrix} R_1 & t_1 \\ 0 & 1 \end{bmatrix} = \begin{bmatrix} R_2 R_1 & R_2\,t_1 + t_2 \\ 0 & 1 \end{bmatrix}
$$

Khối trên bên trái là hàng $(R_2,\ t_2)$ nhân với cột $(R_1,\ 0)$. Khối trên bên phải là cùng hàng đó nhân với cột $(t_1,\ 1)$. Hàng cuối lại cho một hàng số 0 và một số 1. Vì vậy hai phép dời hình nối tiếp nhau tạo thành một phép dời hình.

{% if chain.stated3 == "words" -%}
Điểm của bạn được dời trước tiên bằng ${{ chain.first3 }}$, nên ${{ chain.first3 }}$ đứng bên phải, sát điểm: $M = {{ chain.last3 }}{{ chain.first3 }}$.
{%- else -%}
Thay dòng đầu của chương trình vào dòng thứ hai: `Z = {{ chain.last3 }} @ ({{ chain.first3 }} @ X)`, và đó là $({{ chain.last3 }}{{ chain.first3 }})X$. Vậy $M = {{ chain.last3 }}{{ chain.first3 }}$: phép dời hình của dòng đầu đứng bên phải, sát điểm.
{%- endif %} Với ${{ chain.first3 }}$ là phép dời hình 1 và ${{ chain.last3 }}$ là phép dời hình 2:

$$
R = R_{{ chain.last3 }}\,R_{{ chain.first3 }} = {{ chain.show.R_last3 | tex }} {{ chain.show.R_first3 | tex }} = {{ chain.show.R3 | tex }}
$$

$$
t = R_{{ chain.last3 }}\,t_{{ chain.first3 }} + t_{{ chain.last3 }} = {{ chain.show.turned3 | tex }} + {{ chain.show.t_last3 | tex }} = {{ chain.show.t3 | tex }}
$$

## Vì sao một phần tịnh tiến bị xoay

Hãy theo một điểm $X$. Phép dời hình thứ nhất đặt nó tại $R_1 X + t_1$. Phép dời hình thứ hai nhận cả điểm đó, kể cả phần đã dịch:

$$
R_2\,(R_1 X + t_1) + t_2 = R_2 R_1\,X + R_2\,t_1 + t_2
$$

Khi phép quay thứ hai đến, $t_1$ đã là một phần vị trí của điểm, nên nó bị xoay cùng phần còn lại. Ở đây $t_{{ chain.first3 }} = ({{ chain.show.t_first3 | join(", ") }})$ đã thành $R_{{ chain.last3 }}\,t_{{ chain.first3 }} = ({{ chain.show.turned3 | join(", ") }})$. Phần tịnh tiến $t_2$ đến sau phép quay cuối cùng, nên không gì xoay nó.

![$t_{{ chain.first3 }}$ (mờ, nét đứt) bị xoay bởi $R_{{ chain.last3 }}$, rồi cộng thêm $t_{{ chain.last3 }}$: gộp lại thành $t$ (màu xanh lục).](figure:translation)

Tổng đơn giản $t_A + t_B = ({{ chain.show.t_sum | join(", ") }})$ quên mất điều này. Nó chỉ đúng nếu phép quay thứ hai để nguyên phần tịnh tiến thứ nhất, mà phép quay của bạn thì không.

## Thứ tự kia

Cũng hai ma trận đó nhân theo thứ tự ngược lại sẽ khác của bạn ở cả hai khối. Trong mặt phẳng, như checkpoint 1 đã nói, hai phép quay quanh gốc toạ độ đổi chỗ được, và chỉ các phần tịnh tiến mới phân biệt được hai thứ tự. Trong không gian, chính các phép quay cũng không đổi chỗ được. Hãy nhìn tấm thẻ in chữ F, bị xoay bởi hai phép quay của bạn theo hai thứ tự:

![Thứ tự của bạn: trước tiên $R_{{ chain.first3 }}$, sau đó $R_{{ chain.last3 }}$.](figure:turns_yours)

![Thứ tự kia: trước tiên $R_{{ chain.last3 }}$, sau đó $R_{{ chain.first3 }}$. Tấm thẻ cuối cùng nằm theo một kiểu khác.](figure:turns_swapped)

Bạn có thể thử với một quyển sách: xoay nó một phần tư vòng quanh gáy sách, rồi một phần tư vòng quanh cạnh dưới. Làm lại từ đầu với hai phép xoay theo thứ tự ngược lại. Quyển sách cuối cùng nằm theo hai kiểu khác nhau.

## Nhìn lại checkpoint 2

$T(c)\,R\,T(-c)$ chính là công thức này dùng hai lần, trên các khối của mặt phẳng. Trong $R\,T(-c)$, phép dịch $-c$ tác động trước và phép quay sau nó, nên phép dịch bị xoay: cột là $-Rc$. Trong $T(c)$ nhân với tích đó, phép dịch $c$ tác động sau cùng và không gì xoay nó: cột là $c - Rc$. Hai phép dịch không triệt tiêu nhau, vì một phép đứng ở phía bên kia của một phép quay còn phép kia thì không.

## Tiếp theo

Giờ hãy đưa một điểm qua cùng hai phép dời hình đó.
