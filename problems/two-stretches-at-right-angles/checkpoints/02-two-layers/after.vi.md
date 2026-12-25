## Hai lớp cộng lại thành $M$

$$
L_1 + L_2 = {{ L1_tex | tex }} + {{ L2_tex | tex }} = {{ M | tex }} = M
$$

Vì sao? Hãy cho một lớp (layer) tác động lên một vectơ $w$, rồi dời dấu ngoặc: $(q\,q^\top)\,w = q\,(q^\top w) = (q \cdot w)\,q$. Với $q$ là vectơ đơn vị, đây là cái bóng của $w$ trên đường thẳng của $q$, tức hình chiếu (projection) trong bài *Along the Line and Away from It*. Vậy $L_1$ lấy cái bóng của $w$ trên $q_1$ rồi kéo giãn nó với hệ số $\lambda_1$, còn $L_2$ làm đúng như thế trên $q_2$ với hệ số $\lambda_2$.

![Trái: $w = ({{ w | join(', ') }})$ và hai cái bóng của nó trên $q_1$ (xanh dương) và trên $q_2$ (cam). Phải: mỗi cái bóng được kéo giãn với trị riêng của nó, ${{ lam1 }}$ và ${{ lam2 }}$, và tổng của chúng $Mw = ({{ Mw | join(', ') }})$ (xanh lá). Hai phần không vẽ cùng tỉ lệ.](figure:split_and_stretch)

Hai cái bóng cộng lại thành $w$, vì $q_1$ và $q_2$ vuông góc với nhau. Mỗi cái bóng là một vectơ riêng (eigenvector), nên $M$ kéo giãn nó với đúng hệ số của nó. Vì thế $Mw = L_1 w + L_2 w$ với mọi $w$:

$$
M = \lambda_1\, q_1 q_1^\top + \lambda_2\, q_2 q_2^\top
$$

**Hai phép kéo giãn vuông góc với nhau, và không còn gì khác.** Đặt $q_1$ và $q_2$ vào các cột của một ma trận $Q$, đặt các trị riêng (eigenvalue) lên đường chéo của $\Lambda$, và tổng trên trở thành một tích, $M = Q \Lambda Q^\top$. Đó là $V \Lambda V^{-1}$ của bài *Again and Again*, với một ma trận nghịch đảo (inverse) có sẵn mà không phải tính: $Q$ là [ma trận trực giao (orthogonal matrix)](concept:orthogonal-matrices), nên $Q^{-1} = Q^\top$.

## Lỗi hay gặp

Nếu dùng vectơ riêng với các phần tử nguyên $v = ({{ v1 | join(', ') }})$ thay cho $q_1$, lớp trở thành $\lambda_1\, v v^\top = {{ slip1 | tex }}$: mọi phần tử đều lớn gấp ${{ n }}$ lần, vì $v \cdot v = {{ n }}$. Để dựng một lớp, vectơ phải có độ dài 1.

## Tiếp theo

Một cửa sổ của video có ma trận đối xứng (symmetric matrix) với ba hàng. Ở đó, các góc vuông làm giúp bạn một phần công việc.
