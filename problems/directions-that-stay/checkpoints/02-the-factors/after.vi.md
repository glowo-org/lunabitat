## Vết đổi dấu, và định thức

$$
\det \begin{bmatrix} {{ A[0][0] }} - \lambda & {{ A[0][1] }} \\ {{ A[1][0] }} & {{ A[1][1] }} - \lambda \end{bmatrix} = {{ sh.expand }} = {{ sh.poly }}
$$

Vậy $p = {{ sh.p }}$ và $q = {{ sh.q }}$. Hãy xem chúng đến từ đâu. Tổng các phần tử trên đường chéo của một ma trận được gọi là **vết (trace)** của nó; với $A$ của bạn, vết là ${{ sh.trace_sum }} = {{ sh.trace }}$, và $p$ là số đối của nó. Còn $q$ là định thức (determinant) của chính $A$. Điều này đúng với mọi ma trận 2x2:

$$
\det(A - \lambda I) = \lambda^2 - (\text{vết của } A)\,\lambda + \det A
$$

Đa thức của bạn bằng 0 tại hai chỗ:

$$
{{ sh.poly }} = {{ sh.factored }} = 0 \quad\Longrightarrow\quad \lambda_1 = {{ sh.l1 }}, \quad \lambda_2 = {{ sh.l2 }}
$$

![Định thức của $A - \lambda I$ khi $\lambda$ chạy dọc theo trục số. Nó chỉ bằng 0 tại hai điểm xanh lá: chỉ ở đó $A - \lambda I$ mới ép dẹt mặt phẳng.](figure:where_it_is_zero)

Một trong hai số, ${{ sh.lam }}$, là hệ số của ${{ sh.kept }}$ ở checkpoint 1. Số còn lại, ${{ sh.other }}$, thuộc về một hướng mà bạn chưa thấy.

Có hai cách thử nhanh, dùng được cho mọi cặp trị riêng (eigenvalue). Tổng của chúng là vết, ${{ sh.sum }} = {{ sh.trace }}$. Tích của chúng là định thức, ${{ sh.product }} = {{ sh.det }}$.

*Harris Corner Response* chỉ dùng đúng hai con số này: nó đánh giá một mảnh ảnh (patch) bằng vết và định thức của một ma trận 2x2, và không bao giờ phải giải ra các trị riêng.

## Đường chéo không phải là đáp án

Ta dễ đọc luôn các trị riêng trên đường chéo: ${{ A[0][0] }}$ và ${{ A[1][1] }}$. Tổng của chúng đúng, nhưng tích của chúng, ${{ sh.ad }}$, không phải là ${{ sh.det }}$: nó thiếu tích ${{ sh.bc }}$ của hai phần tử kia. Chỉ khi một trong hai phần tử kia bằng 0 thì các trị riêng mới nằm trên đường chéo.

## Tiếp theo

Bạn đã biết $A$ kéo giãn theo những hệ số nào. Bạn chưa biết nó kéo giãn dọc theo những hướng nào.
