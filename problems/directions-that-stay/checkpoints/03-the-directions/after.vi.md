## Chỉ còn một phương trình

Trừ $\lambda_1 = {{ sh.l1 }}$ khỏi cả hai phần tử trên đường chéo của $A$:

$$
A - \lambda_1 I = {{ sh.M1 | tex }}
$$

Định thức (determinant) của ma trận này bằng 0, nên hàng thứ hai của nó là một bội của hàng thứ nhất. Cả hai hàng nói cùng một điều:

$$
{{ sh.eq1 }} = 0
$$

Một phương trình cho hai ẩn để lại cả một đường thẳng nghiệm. Lấy một nghiệm bất kỳ, trừ $(0, 0)$:

$$
v_1 = {{ sh.v1 | tex }}
$$

Làm tương tự với $\lambda_2 = {{ sh.l2 }}$:

$$
A - \lambda_2 I = {{ sh.M2 | tex }} \qquad { {{ sh.eq2 }} } = 0 \qquad v_2 = {{ sh.v2 | tex }}
$$

Hãy thử lại bằng một phép nhân, như ở checkpoint 1: $Av_1 = ({{ sh.Av1 | join(', ') }})$, tức là ${{ sh.l1 }}\,v_1$, và $Av_2 = ({{ sh.Av2 | join(', ') }})$, tức là ${{ sh.l2 }}\,v_2$. Và $v_{{ sh.which }}$ nằm trên đường thẳng của mũi tên ${{ sh.kept }}$ ở checkpoint 1, đúng như bạn chờ đợi.

## Hàng là câu hỏi, không phải đáp án

Hàng $({{ sh.row | join(', ') }})$ của $A - \lambda_1 I$ chứa hai hệ số của phương trình. Vectơ riêng (eigenvector) là nghiệm của phương trình đó, và nó vuông góc với hàng này. Bản thân hàng thì không phải là vectơ riêng: $A$ đưa nó tới $({{ sh.row_image | join(', ') }})$, không phải là bội của nó.

## Phép biến dạng của bạn trên lưới riêng của nó

![Giờ giấy được kẻ dọc theo $v_1$ và $v_2$ (mờ). Nét đứt: một ô lưới trước phép biến dạng. Tím: chính ô đó sau phép biến dạng, với $Av_1$ và $Av_2$ nằm dọc theo hai cạnh của nó.](figure:on_its_own_grid)

Trên giấy kẻ ô vuông, phép biến dạng (warp) kéo chữ cái méo đi theo một kiểu khó diễn tả bằng lời. Trên giấy kẻ dọc theo $v_1$ và $v_2$, nó chỉ là hai phép kéo giãn: nhân với ${{ sh.l1 }}$ dọc theo $v_1${% if sh.l1_negative %}, trong đó dấu trừ lật ô lưới sang phía bên kia,{% endif %} và nhân với ${{ sh.l2 }}$ dọc theo $v_2$. Trong cơ sở (basis) $(v_1, v_2)$, ma trận của phép biến dạng là

$$
D = \begin{bmatrix} {{ sh.l1 }} & 0 \\ 0 & {{ sh.l2 }} \end{bmatrix}
$$

Đây là kiểu ma trận đơn giản mà bạn đã gặp trong *Same Map, Other Axes*. Ở đó cơ sở được cho sẵn; giờ thì bạn tự tìm ra được nó.

## Tiếp theo

Một ánh xạ (map) của mặt phẳng có thể có hai hướng được giữ nguyên. Ánh xạ tiếp theo tác động lên không gian: phép quay của một máy ảnh.
