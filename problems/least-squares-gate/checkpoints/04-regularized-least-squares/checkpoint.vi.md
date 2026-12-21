---
title: "Trọng số và hãm: hai thay đổi cho phép khớp"
label_flow_w: "Luồng của $A\,f \approx b$ với $A = {{ win.A | tex }}$ và $b = {{ k4.b | tex }}$ làm cho $\sum_i w_i\,e_i^2$ nhỏ nhất có thể, với trọng số ${{ k4.w }}$ ở điểm ảnh {{ k4.heavy_no }} và trọng số 1 ở hai điểm ảnh còn lại: $u$ ở ô trên, $v$ ở ô dưới"
label_flow_d: "Luồng làm cho $\sum_i e_i^2 + \lambda\,\lVert f - f_0 \rVert^2$ nhỏ nhất có thể, với mọi trọng số bằng 1, $\lambda = {{ k4.lam }}$ và $f_0 = {{ k4.prior_pair }}$: $u$ ở ô trên, $v$ ở ô dưới"
---
Nhiều khung hình sau đó, ba điểm ảnh của cửa sổ của bạn cho $I_t = ({{ k4.it_list }})$. Các gradient vẫn như trước:

$$
A = {{ win.A | tex }} \qquad b = {{ k4.b | tex }}
$$

Ở khung hình ngay trước khung hình này, bộ theo dõi (tracker) đã tìm ra luồng (flow) $f_0 = {{ k4.prior_pair }}$.

![Các đường thẳng của ba điểm ảnh ở khung hình này, mỗi đường mang số của điểm ảnh của nó. Đường đậm thuộc về điểm ảnh {{ k4.heavy_no }}. Điểm $f_0$ là luồng của khung hình trước.](figure:later_frame)

Giờ bộ theo dõi thay đổi phép khớp theo hai cách. Hãy xét từng cách một: mỗi luồng trong hai luồng dưới đây đều bắt đầu lại từ $A$ và $b$.

**Trọng số (weight).** Bộ theo dõi tin điểm ảnh {{ k4.heavy_no }} hơn hai điểm ảnh còn lại, vì cho tới giờ độ sáng của nó ít nhiễu nhất. Phương trình của nó được tính {{ k4.times }}: nó có trọng số $w = {{ k4.w }}$, và hai điểm ảnh còn lại có trọng số 1. Bộ theo dõi tìm luồng làm cho tổng bình phương có trọng số của các phần dư (leftover) nhỏ nhất có thể:

$$
\sum_i w_i\,e_i^2
$$

**Hãm (damping).** Mọi điểm ảnh lại được tính một lần. Bộ theo dõi không nghĩ rằng chuyển động thay đổi nhiều từ khung hình này sang khung hình kế tiếp, nên nó giữ luồng ở gần $f_0$. Nó tìm luồng làm cho tổng sau nhỏ nhất có thể, với $\lambda = {{ k4.lam }}$:

$$
\sum_i e_i^2 + \lambda\,\lVert f - f_0 \rVert^2
$$

Trong cả hai tổng, $e = b - A\,f$ là các phần dư của ba điểm ảnh.

## Cần nộp

- Luồng bình phương tối thiểu **có trọng số** (weighted): $u$ ở ô trên, $v$ ở ô dưới.
- Luồng **có hãm** (damped), với mọi trọng số bằng 1: $u$ ở ô trên, $v$ ở ô dưới.

Cả hai phải chính xác. Phân số thì gõ đúng như nó, ví dụ `-7/11`. Checkpoint được chấp nhận khi cả hai đều đúng.
