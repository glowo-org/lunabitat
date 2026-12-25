---
title: "Trị kỳ dị: luồng mà cửa sổ đọc mạnh nhất"
label_sigmas: "Hai trị kỳ dị của $A = {{ A | tex }}$: $\sigma_1$, giá trị lớn nhất của $\lVert A\,d \rVert$ trong mọi luồng đơn vị $d$, ở ô trên, và $\sigma_2$, giá trị nhỏ nhất, ở ô dưới. Gõ căn bậc hai như `sqrt(19)`"
label_v1: "$v_1$: một luồng đơn vị $d$ có $\lVert A\,d \rVert = \sigma_1$, phần tử $u$ ở ô trên. Gõ căn bậc hai như `3/sqrt(19)`"
label_a1: "$A\,v_1$: số đọc của ba điểm ảnh ứng với luồng đó, điểm ảnh 1 ở ô trên cùng"
---
Cửa sổ thứ nhất của bạn, với gradient của điểm ảnh $i$ ở hàng $i$:

$$
A = {{ A | tex }}
$$

![Cửa sổ của bạn. Mũi tên trên mỗi điểm ảnh là gradient của nó, và hai số bên dưới là $(I_x, I_y)$.](figure:window_a)

Với một luồng đơn vị (unit flow) $d$, ba điểm ảnh đọc được $A\,d$. Hai **trị kỳ dị (singular value)** $\sigma_1 \ge \sigma_2$ của $A$ là độ dài $\lVert A\,d \rVert$ lớn nhất và nhỏ nhất trong mọi luồng đơn vị.

## Cần nộp

- $\sigma_1$ ở ô trên và $\sigma_2$ ở ô dưới.
- $v_1$: một luồng đơn vị có $\lVert A\,v_1 \rVert = \sigma_1$, phần tử $u$ ở ô trên. Dấu nào trong hai dấu cũng được chấp nhận.
- $A\,v_1$: ba số đọc (reading) ứng với luồng đó, điểm ảnh 1 ở ô trên cùng. Dấu nào trong hai dấu cũng được chấp nhận.
