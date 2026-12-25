---
title: "Ma trận đối xứng: hai hướng của mảnh ảnh"
label_lams: "Hai trị riêng của $M = {{ M | tex }}$, theo thứ tự nào cũng được"
label_q1: "$q_1$: một vectơ riêng đơn vị ứng với trị riêng **lớn hơn** $\lambda_1$ của $M$, phần tử $x$ ở ô trên. Gõ căn bậc hai như `5/sqrt(41)`"
label_q2: "$q_2$: một vectơ riêng đơn vị ứng với trị riêng **nhỏ hơn** $\lambda_2$ của $M$, phần tử $x$ ở ô trên"
label_L1: "Lớp $L_1 = \lambda_1\, q_1 q_1^\top$ của $M$, từng phần tử"
---
Giờ đến hình ảnh bên trong mảnh ảnh (patch). Ba điểm ảnh của nó, mỗi điểm ảnh có một **gradient** $(I_x, I_y)$: độ sáng tăng nhanh đến đâu theo chiều sang phải, và nhanh đến đâu theo chiều đi xuống. Viết mỗi gradient thành một hàng, ta được bảng $G$, và $M = G^\top G$ là **tensor cấu trúc (structure tensor)** của mảnh ảnh:

$$
G = {{ G | tex }} \qquad M = G^\top G = {{ M | tex }}
$$

![Ba điểm ảnh của bạn. Mỗi điểm ảnh được tô sáng dần theo hướng độ sáng tăng, mũi tên là gradient của nó, và hai số bên dưới là $(I_x, I_y)$.](figure:your_pixels)

## Cần nộp

- Hai trị riêng (eigenvalue) của $M$, theo thứ tự nào cũng được.
- $q_1$, một vectơ riêng (eigenvector) **đơn vị (unit)** ứng với trị riêng lớn hơn $\lambda_1$, và $q_2$, một vectơ riêng đơn vị ứng với trị riêng nhỏ hơn: phần tử $x$ ở ô trên. Dấu nào trong hai dấu cũng được chấp nhận. Căn bậc hai thì cứ gõ nguyên dạng, chẳng hạn `5/sqrt(41)`.
- **Lớp (layer)** $L_1 = \lambda_1\, q_1 q_1^\top$ của $M$, trong đó $q_1 q_1^\top$ là một cột nhân với một hàng: hai hàng, mỗi hàng hai ô.
