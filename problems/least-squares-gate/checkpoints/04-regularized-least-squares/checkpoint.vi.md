---
title: "Trọng số và hãm: hai thay đổi cho phép khớp"
label_flow_w: "Luồng của $A\,f \approx b$ với $A = {{ win.A | tex }}$ và $b = {{ k4.b | tex }}$ làm cho $\sum_i w_i\,e_i^2$ nhỏ nhất có thể, với trọng số ${{ k4.w }}$ ở điểm ảnh {{ k4.heavy_no }} và trọng số 1 ở hai điểm ảnh còn lại: $u$ ở ô trên, $v$ ở ô dưới"
label_flow_d: "Luồng làm cho $\sum_i e_i^2 + \lambda\,\lVert f - f_0 \rVert^2$ nhỏ nhất có thể, với mọi trọng số bằng 1, $\lambda = {{ k4.lam }}$ và $f_0 = {{ k4.prior_pair }}$: $u$ ở ô trên, $v$ ở ô dưới"
---
Nhiều khung hình sau đó, ba điểm ảnh trong cửa sổ của bạn cho $I_t = ({{ k4.it_list }})$:

$$
A = {{ win.A | tex }} \qquad b = {{ k4.b | tex }}
$$

Ở khung hình ngay trước đó, bộ theo dõi (tracker) đã tìm được luồng (flow) $f_0 = {{ k4.prior_pair }}$.

![Đường thẳng của ba điểm ảnh ở khung hình này, mỗi đường mang số của điểm ảnh của nó. Đường đậm là của điểm ảnh {{ k4.heavy_no }}. Điểm $f_0$ là luồng của khung hình trước.](figure:later_frame)

Bây giờ bộ theo dõi thay đổi phép khớp theo hai cách. Hãy xét từng cách một: cách nào cũng bắt đầu lại từ $A$ và $b$. Trong cả hai, $e = b - A\,f$ là các phần dư (leftover) của ba điểm ảnh.

**Trọng số (weight).** Cho tới giờ, độ sáng của điểm ảnh {{ k4.heavy_no }} ít nhiễu nhất, nên bộ theo dõi tin nó hơn. Điểm ảnh này có trọng số $w = {{ k4.w }}$, hai điểm ảnh còn lại có trọng số 1. Luồng **có trọng số (weighted)** làm cho tổng này nhỏ nhất có thể:

$$
\sum_i w_i\,e_i^2
$$

**Hãm (damping).** Mọi trọng số trở lại bằng 1. Từ khung hình này sang khung hình kế tiếp, chuyển động thường không đổi nhiều, nên bộ theo dõi giữ cho luồng ở gần $f_0$. Với $\lambda = {{ k4.lam }}$, luồng **có hãm (damped)** làm cho tổng này nhỏ nhất có thể:

$$
\sum_i e_i^2 + \lambda\,\lVert f - f_0 \rVert^2
$$

## Cần nộp

- Luồng **có trọng số**: $u$ ở ô trên, $v$ ở ô dưới.
- Luồng **có hãm**: $u$ ở ô trên, $v$ ở ô dưới.
