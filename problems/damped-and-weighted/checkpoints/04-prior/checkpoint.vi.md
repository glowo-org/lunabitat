---
title: Tiên nghiệm từ khung hình trước
label_flow: "Luồng của cửa sổ trên cạnh của bạn, hãm với $\lambda = {{ k4.lam }}$ về phía tiên nghiệm $f_0 = {{ k4.prior_pair }}$: $u$ ở ô trên, $v$ ở ô dưới"
---
## Một niềm tin tốt hơn số 0

Các điểm ảnh giả của phép hãm (damping) nói $u = 0$ và $v = 0$. Đó là một niềm tin về chuyển động, có từ trước khi nhìn bất kỳ điểm ảnh nào: "cửa sổ không di chuyển". Một niềm tin như vậy gọi là **tiên nghiệm (prior)**.

Bộ theo dõi (tracker) có một tiên nghiệm tốt hơn. Nó vừa theo dõi chính điểm này từ khung hình trước đó, và các vật hiếm khi đổi chuyển động từ khung hình này sang khung hình kế tiếp. Vì vậy hãy để các điểm ảnh giả nói "cửa sổ di chuyển như lần trước". Gọi luồng (flow) của khung hình trước là $f_0 = (u_0, v_0)$. Giờ các điểm ảnh giả nói $u = u_0$ và $v = v_0$, mỗi điểm ảnh có trọng số (weight) $\lambda$.

Gradient của chúng vẫn là $(1, 0)$ và $(0, 1)$, nên ma trận được cộng $\lambda$ trên đường chéo như trước. Chỉ $b$ của chúng thay đổi, từ 0 thành $u_0$ và $v_0$. Theo quy tắc của checkpoint 1, một hàng có trọng số $\lambda$ cộng vào vế phải $\lambda$ nhân $b$ của nó nhân gradient của nó:

$$
(A^\top A + \lambda I)\,f = A^\top b + \lambda\,f_0
$$

Luồng giải hệ này làm cho $\sum_i e_i^2 + \lambda\,\lVert f - f_0 \rVert^2$ nhỏ nhất có thể: các phần dư (leftover) của những điểm ảnh thật, cộng với một cái giá cho khoảng cách tới tiên nghiệm. Với $f_0 = (0, 0)$, nó là phép hãm của hai checkpoint vừa rồi.

Đây lại là trường hợp nhỏ của checkpoint 2: các gradient $(1, 1)$ và $(2, 2)$, $b = (2, 6)$, và $\lambda = 2$. Lấy tiên nghiệm $f_0 = (5, -1)$. Vế phải trở thành $(14, 14) + 2 \cdot (5, -1) = (24, 12)$:

$$
\begin{bmatrix} 7 & 5 \\ 5 & 7 \end{bmatrix} f = \begin{bmatrix} 24 \\ 12 \end{bmatrix} \qquad f = \begin{bmatrix} \tfrac{9}{2} \\[0.35em] -\tfrac{3}{2} \end{bmatrix}
$$

## Lại là cửa sổ trên cạnh

Lấy cửa sổ trên cạnh (edge) của bạn ở checkpoint 2, cửa sổ mà dữ liệu không quyết định được:

{% for q in k4.pixels -%}
- điểm ảnh {{ q.no }}: $I_x = {{ q.ix }}$, $I_y = {{ q.iy }}$, $I_t = {{ q.it }}$, nên ${{ q.eq }}${{ ";" if not loop.last else "." }}
{% endfor %}
Các tổng thường của nó là các tổng của checkpoint 2:

$$
A^\top A = {{ k4.N | tex }} \qquad A^\top b = {{ k4.r | tex }}
$$

Ở khung hình trước, điểm này đã di chuyển $f_0 = {{ k4.prior_pair }}$.

![Cửa sổ trên cạnh của bạn trong mặt phẳng luồng: ba đường thẳng song song của các điểm ảnh, và tiên nghiệm $f_0$, luồng của khung hình trước, vẽ thành một điểm. Điểm ảnh 1 màu xanh dương, điểm ảnh 2 màu cam, điểm ảnh 3 màu xanh ngọc.](figure:edge_prior)

## Nhiệm vụ

Tìm luồng của cửa sổ trên cạnh của bạn, hãm về phía tiên nghiệm $f_0 = {{ k4.prior_pair }}$ với $\lambda = {{ k4.lam }}$. $\lambda$ này không phải $\lambda$ của checkpoint 2.

## Cần nộp

Luồng: $u$ ở ô trên, $v$ ở ô dưới. Gõ phân số ở dạng phân số, chẳng hạn `-19/11`.

Checkpoint được chấp nhận khi luồng đúng. Một cách kiểm tra trước khi nộp: thay luồng của bạn vào cả hai phương trình của $(A^\top A + \lambda I)\,f = A^\top b + \lambda\,f_0$.
