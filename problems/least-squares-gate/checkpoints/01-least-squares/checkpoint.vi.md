---
title: "Bình phương tối thiểu: luồng của một khung hình"
label_flow: "Luồng bình phương tối thiểu $f = (u, v)$ của $A\,f \approx b$ với $A = {{ win.A | tex }}$ và $b = {{ k1.b | tex }}$: $u$ ở ô trên, $v$ ở ô dưới"
label_e: "Các phần dư $e = b - A\,f$ của luồng đó: điểm ảnh 1 ở ô trên cùng, điểm ảnh 3 ở ô dưới cùng"
label_sse: "Tổng bình phương của ba phần dư đó"
---
Đây là cửa sổ của bạn. Bộ theo dõi (tracker) đã đo gradient của ba điểm ảnh của nó, và đo xem ở khung hình 1 mỗi điểm ảnh sáng hơn bao nhiêu so với khung hình trước:

{% for q in k1.pixels -%}
- điểm ảnh {{ q.no }}: $I_x = {{ q.ix }}$, $I_y = {{ q.iy }}$, $I_t = {{ q.it }}$, nên ${{ q.eq }}${{ ";" if not loop.last else "." }}
{% endfor %}
![Trái: cửa sổ của bạn. Mỗi điểm ảnh được tô sáng dần theo hướng độ sáng của nó tăng, mũi tên là gradient của nó, và hai số bên dưới là $(I_x, I_y)$. Phải: các đường thẳng của ba điểm ảnh ở khung hình 1, mỗi đường mang số của điểm ảnh của nó. Không điểm nào nằm trên cả ba đường.](figure:first_frame)

Ba phương trình gộp lại là $A\,f \approx b$:

$$
A = {{ win.A | tex }} \qquad b = {{ k1.b | tex }}
$$

## Cần nộp

- **Luồng bình phương tối thiểu** (least-squares flow) $f = (u, v)$ của khung hình này: luồng làm cho tổng bình phương các phần dư nhỏ nhất có thể. Đặt $u$ ở ô trên và $v$ ở ô dưới.
- Ba **phần dư** (leftover) của luồng đó, $e = b - A\,f$, giá trị đo được trừ giá trị khớp: điểm ảnh 1 ở ô trên cùng, điểm ảnh 3 ở ô dưới cùng.
- **Tổng bình phương** của ba phần dư đó: một số.

Cả ba phải chính xác. Phân số thì gõ đúng như nó, ví dụ `-13/11`. Checkpoint được chấp nhận khi cả ba đều đúng.
