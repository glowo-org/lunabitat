---
title: "Bình phương tối thiểu: luồng của một khung hình"
label_flow: "Luồng bình phương tối thiểu $f = (u, v)$ của $A\,f \approx b$ với $A = {{ win.A | tex }}$ và $b = {{ k1.b | tex }}$: $u$ ở ô trên, $v$ ở ô dưới"
label_e: "Các phần dư $e = b - A\,f$ của luồng đó: điểm ảnh 1 ở ô trên cùng, điểm ảnh 3 ở ô dưới cùng"
label_sse: "Tổng bình phương của ba phần dư đó"
---
Đây là cửa sổ của bạn. Ở khung hình 1, ba điểm ảnh của nó cho $I_t = ({{ k1.it_list }})$, nên ta có $A\,f \approx b$ với

$$
A = {{ win.A | tex }} \qquad b = {{ k1.b | tex }}
$$

![Trái: cửa sổ của bạn. Mỗi điểm ảnh được tô sáng dần theo hướng độ sáng tăng, mũi tên là gradient của nó, và hai số bên dưới là $(I_x, I_y)$. Phải: đường thẳng của ba điểm ảnh ở khung hình 1, mỗi đường mang số của điểm ảnh của nó.](figure:first_frame)

## Cần nộp

- **Luồng bình phương tối thiểu (least-squares flow)** $f = (u, v)$ của khung hình 1, tức luồng có tổng bình phương các phần dư nhỏ nhất: $u$ ở ô trên, $v$ ở ô dưới.
- Ba **phần dư (leftover)** của luồng đó, $e = b - A\,f$: điểm ảnh 1 ở ô trên cùng, điểm ảnh 3 ở ô dưới cùng.
- **Tổng bình phương** của ba phần dư đó: một số.
