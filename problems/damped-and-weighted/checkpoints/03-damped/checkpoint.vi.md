---
title: Hãm một cửa sổ tốt
label_flow: "Luồng có hãm của cửa sổ thứ nhất của bạn với $\lambda = {{ k3.lam }}$, mỗi điểm ảnh tính một lần: $u$ ở ô trên, $v$ ở ô dưới"
label_sse_plain: "Tổng bình phương các phần dư của luồng bình phương tối thiểu không hãm $f = {{ k3.plain_pair }}$ ở ba điểm ảnh"
label_sse_damped: "Tổng bình phương các phần dư của luồng có hãm của bạn ở ba điểm ảnh: chỉ $e = b - A\,f$, không có $\lambda\,(u^2 + v^2)$"
---
Bộ theo dõi (tracker) dùng công thức có hãm (damped) cho mọi cửa sổ, vì nó không thể biết cửa sổ nào nằm trên một cạnh (edge):

$$
(A^\top A + \lambda I)\,f = A^\top b
$$

Vì vậy cả những cửa sổ tự quyết định được cũng bị hãm. Ở bước này bạn đo xem việc đó phải trả giá bao nhiêu.

## Quay lại cửa sổ thứ nhất

Đây lại là cửa sổ của checkpoint 1. Lần này mỗi điểm ảnh được tính một lần.

{% for q in k3.pixels -%}
- điểm ảnh {{ q.no }}: $I_x = {{ q.ix }}$, $I_y = {{ q.iy }}$, $I_t = {{ q.it }}$, nên ${{ q.eq }}${{ ";" if not loop.last else "." }}
{% endfor %}
![Ba đường thẳng của cửa sổ thứ nhất của bạn trong mặt phẳng luồng, mỗi đường mang số của điểm ảnh của nó.](figure:corner_lines)

Các đường thẳng cắt nhau, nên bình phương tối thiểu (least squares) không hãm có đúng một đáp án:

$$
A^\top A = {{ k3.N0 | tex }} \qquad A^\top b = {{ k3.r0 | tex }} \qquad f = {{ k3.plain | tex }}
$$

Không luồng (flow) nào khác có tổng bình phương các phần dư (leftover) nhỏ hơn. Luồng có hãm là một luồng khác, nên nó khớp với ba điểm ảnh kém hơn. Kém hơn bao nhiêu?

## Ví dụ

Lấy lại ví dụ của checkpoint 1, với các phương trình $u = 2$, $v = 1$ và $u + v = 5$. Luồng không hãm $\left(\tfrac{8}{3},\ \tfrac{5}{3}\right)$ để lại các phần dư $-\tfrac{2}{3}$, $-\tfrac{2}{3}$ và $\tfrac{2}{3}$. Tổng bình phương của chúng là $\tfrac{4}{3}$. Bây giờ hãm với $\lambda = 1$:

$$
\begin{bmatrix} 3 & 1 \\ 1 & 3 \end{bmatrix} f = \begin{bmatrix} 7 \\ 6 \end{bmatrix} \qquad f = \begin{bmatrix} \tfrac{15}{8} \\[0.35em] \tfrac{11}{8} \end{bmatrix}
$$

Luồng này để lại $2 - \tfrac{15}{8} = \tfrac{1}{8}$, rồi $1 - \tfrac{11}{8} = -\tfrac{3}{8}$, rồi $5 - \tfrac{26}{8} = \tfrac{14}{8}$. Tổng bình phương là $\tfrac{103}{32}$, hơn 3 một chút.

## Cần nộp

Với cửa sổ của bạn, khi mọi trọng số (weight) bằng 1:

- Luồng có hãm với $\lambda = {{ k3.lam }}$: $u$ ở ô trên, $v$ ở ô dưới.
- Tổng bình phương các phần dư của luồng không hãm $f = {{ k3.plain_pair }}$: một số.
- Tổng bình phương các phần dư của luồng có hãm của bạn: một số. Bạn có thể gõ luôn cả tổng, chẳng hạn `(1/8)^2 + (3/8)^2 + (14/8)^2`.

Phần dư là $e_i = b_i - (I_x\,u + I_y\,v)$ ở một trong ba điểm ảnh thật. Các điểm ảnh giả không được tính vào hai tổng này.
