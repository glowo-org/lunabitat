---
title: Hãm một cửa sổ tốt
label_flow: "Luồng có hãm của cửa sổ thứ nhất của bạn với $\lambda = {{ k3.lam }}$, mỗi điểm ảnh tính một lần: $u$ ở ô trên, $v$ ở ô dưới"
label_sse_plain: "Tổng bình phương các phần dư của luồng bình phương tối thiểu thường $f = {{ k3.plain_pair }}$ ở ba điểm ảnh"
label_sse_damped: "Tổng bình phương các phần dư của luồng có hãm của bạn ở ba điểm ảnh: chỉ $e = b - A\,f$, không có $\lambda\,(u^2 + v^2)$"
---
## Quay lại cửa sổ thứ nhất

Đây lại là cửa sổ của checkpoint 1. Lần này không điểm ảnh nào đặc biệt: mỗi điểm ảnh được tính một lần.

{% for q in k3.pixels -%}
- điểm ảnh {{ q.no }}: $I_x = {{ q.ix }}$, $I_y = {{ q.iy }}$, $I_t = {{ q.it }}$, nên ${{ q.eq }}${{ ";" if not loop.last else "." }}
{% endfor %}
![Ba đường thẳng của cửa sổ thứ nhất của bạn trong mặt phẳng luồng, mỗi đường mang số của điểm ảnh của nó. Giờ cả ba được tính như nhau.](figure:corner_lines)

Các đường thẳng của nó cắt nhau, nên dữ liệu quyết định được, và bình phương tối thiểu (least squares) thường có một đáp án. Bạn đã thấy các tổng thường sau checkpoint 1:

$$
A^\top A = {{ k3.N0 | tex }} \qquad A^\top b = {{ k3.r0 | tex }} \qquad f = {{ k3.plain | tex }}
$$

## Vì sao phải hãm một cửa sổ vẫn dùng được?

Có hai lý do.

Lý do thứ nhất là bộ theo dõi (tracker) không thể chia các cửa sổ của nó thành cửa sổ tốt và cửa sổ trên cạnh (edge). Phần lớn cửa sổ là một thứ ở giữa. Vì vậy nó dùng một công thức cho tất cả, và công thức đó có $\lambda$:

$$
(A^\top A + \lambda I)\,f = A^\top b
$$

Lý do thứ hai là một cửa sổ quyết định được vẫn có thể quyết định tồi. Nếu các gradient của nó gần như cùng một hướng, các đường thẳng của nó gần như song song. Chúng có cắt nhau, nhưng chỉ một chút nhiễu trong một $I_t$ đã đẩy giao điểm đi rất xa. Các điểm ảnh giả của phép hãm (damping) giữ luồng (flow) lại, và nó chạy theo nhiễu ít hơn.

Nhưng cái gì cũng có giá. Luồng bình phương tối thiểu thường có tổng bình phương các phần dư (leftover) nhỏ nhất mà một luồng có thể có. Luồng có hãm là một luồng khác, nên nó khớp ba điểm ảnh kém hơn. Trong checkpoint này bạn đo xem nó kém hơn bao nhiêu.

## Ví dụ

Lấy lại cửa sổ trong ví dụ của checkpoint 1: các phương trình $u = 2$, $v = 1$ và $u + v = 5$, với $A^\top A = \begin{bmatrix} 2 & 1 \\ 1 & 2 \end{bmatrix}$ và $A^\top b = (7, 6)$. Luồng thường của nó là $\left(\tfrac{8}{3},\ \tfrac{5}{3}\right)$, và để lại các phần dư $-\tfrac{2}{3}$, $-\tfrac{2}{3}$ và $\tfrac{2}{3}$. Bình phương của chúng cộng lại bằng $\tfrac{4}{3}$.

Hãm nó với $\lambda = 1$:

$$
\begin{bmatrix} 3 & 1 \\ 1 & 3 \end{bmatrix} f = \begin{bmatrix} 7 \\ 6 \end{bmatrix} \qquad f = \begin{bmatrix} \tfrac{15}{8} \\[0.35em] \tfrac{11}{8} \end{bmatrix}
$$

Các phần dư của luồng này là $2 - \tfrac{15}{8} = \tfrac{1}{8}$, rồi $1 - \tfrac{11}{8} = -\tfrac{3}{8}$, rồi $5 - \tfrac{26}{8} = \tfrac{14}{8}$. Bình phương của chúng cộng lại bằng $\tfrac{1 + 9 + 196}{64} = \tfrac{103}{32}$, hơn 3 một chút. Phép khớp đã kém đi: từ $\tfrac{4}{3}$ thành $\tfrac{103}{32}$.

## Nhiệm vụ

Với cửa sổ của bạn, mọi trọng số (weight) bằng 1:

1. Tìm luồng có hãm với $\lambda = {{ k3.lam }}$.
2. Tìm tổng bình phương các phần dư của luồng thường $f = {{ k3.plain_pair }}$.
3. Tìm tổng bình phương các phần dư của luồng có hãm của bạn.

Một phần dư là $e_i = b_i - (I_x\,u + I_y\,v)$ ở một trong ba điểm ảnh thật. Các điểm ảnh giả không thuộc các tổng này.

## Cần nộp

- Luồng có hãm: $u$ ở ô trên, $v$ ở ô dưới.
- Tổng bình phương của luồng thường: một số.
- Tổng bình phương của luồng có hãm: một số. Bạn có thể gõ chính tổng đó, chẳng hạn `(1/8)^2 + (3/8)^2 + (14/8)^2`.

Checkpoint được chấp nhận khi cả ba đều đúng.
