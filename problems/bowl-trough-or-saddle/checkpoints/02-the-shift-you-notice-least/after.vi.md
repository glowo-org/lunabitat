## Dọc theo các vectơ riêng, không còn số hạng chéo

Ma trận $M$ của bạn có $\det(M - \lambda I) = {{ sh.poly }} = {{ sh.factored }}$, nên các trị riêng (eigenvalue) là $\lambda_1 = {{ lam1 }}$ và $\lambda_2 = {{ lam2 }}$, với các vectơ riêng (eigenvector) đơn vị

$$
q_1 = {{ sh.q1 }} \qquad q_2 = {{ sh.q2 }}
$$

Đặt $d = s\,q_1 + t\,q_2$ vào dạng toàn phương (quadratic form). $M$ chỉ kéo giãn các vectơ riêng của nó, nên $M d = \lambda_1 s\,q_1 + \lambda_2 t\,q_2$. Giờ nhân với $d^\top$ từ bên trái. Vì $q_1 \cdot q_2 = 0$ nên các tích chéo bằng 0, và vì cả hai đều có độ dài 1 nên phần còn lại là

$$
E(d) = \lambda_1 s^2 + \lambda_2 t^2 = {{ sh.form_st }}
$$

Vẫn là mặt cong đó, mà không còn số hạng chéo (cross term). Tương tự, bình phương độ dài của $d$ là $s^2 + t^2$, nên một phép dịch đơn vị có $s^2 + t^2 = 1$. Khi đó $E$ là ${{ lam1 }}$ và ${{ lam2 }}$ trộn với nhau, theo hai trọng số $s^2$ và $t^2$ có tổng bằng 1. Nó nhỏ nhất khi toàn bộ trọng số dồn vào số nhỏ hơn, $s = 0$, và lớn nhất khi dồn vào số lớn hơn, $t = 0$:

$$
E_{\min} = \lambda_2 = {{ lam2 }} \ \text{ tại } d = \pm q_2 \qquad E_{\max} = \lambda_1 = {{ lam1 }} \ \text{ tại } d = \pm q_1
$$

![Trái: $q_1$ (xanh dương) và $q_2$ (cam) trên đường tròn các phép dịch đơn vị. Phải: sai số của phép dịch đơn vị ở mỗi góc, quay từ trục $u$ về phía trục $v$. Nó thấp nhất tại $\pm q_2$ và cao nhất tại $\pm q_1$, cách nhau một góc vuông.](figure:around_the_circle)

Điều này đúng với mọi ma trận đối xứng (symmetric matrix): trên các vectơ đơn vị, $x^\top M x$ chạy từ trị riêng nhỏ nhất tới trị riêng lớn nhất.

## Hai trục bạn đã đo không phải là chỗ nhỏ nhất và lớn nhất

{% if sh.equal_axes -%}
Bạn đo được ${{ E10 }}$ dọc theo $u$ và cũng đúng số đó dọc theo $v$. Như vậy không có nghĩa là mặt cong tròn đều: cả hai giá trị đều nằm giữa ${{ lam2 }}$ và ${{ lam1 }}$.
{%- else -%}
Trong hai phép dịch đơn vị đã đo, phép dịch dọc theo ${{ sh.axis_low }}$ có sai số nhỏ hơn, ${{ sh.E_axis_low }}$. Nhưng sai số nhỏ nhất trên đường tròn là ${{ lam2 }}$, và nó nằm dọc theo $q_2$, ở giữa hai trục.
{%- endif %} Đường chéo của $M$ chỉ chứa các sai số dọc theo $u$ và $v$. Những gì xảy ra ở giữa nằm trong $b$.

Đây là lý do Shi–Tomasi chấm điểm một cửa sổ bằng $\lambda_2$: đó là sai số theo hướng yếu nhất.

## Tiếp theo

Phép dịch đơn vị dọc theo $q_2$ gây ra ít sai số nhất. Vậy cửa sổ trượt được bao xa trước khi sai số lên tới một mức cho trước?
