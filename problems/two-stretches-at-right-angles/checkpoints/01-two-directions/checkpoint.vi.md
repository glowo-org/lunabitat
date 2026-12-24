---
title: Hai hướng của một cửa sổ
label_lams: "Hai trị riêng của $M = {{ M | tex }}$, theo thứ tự nào cũng được"
label_q1: "$q_1$: một vectơ riêng đơn vị ứng với trị riêng **lớn hơn** của $M$, phần tử $x$ ở ô trên. Gõ căn bậc hai như `4/sqrt(17)`"
label_q2: "$q_2$: một vectơ riêng đơn vị ứng với trị riêng **nhỏ hơn** của $M$, phần tử $x$ ở ô trên"
---
Đây là cửa sổ của bạn: ba điểm ảnh, mỗi điểm ảnh một gradient.

![Cửa sổ của bạn. Mỗi điểm ảnh được tô sáng dần theo hướng độ sáng tăng, và mũi tên là gradient $(I_x, I_y)$ của nó, với $y$ hướng xuống.](figure:your_window)

Viết mỗi gradient thành một hàng, bạn được bảng $G$, và $M = G^\top G$ là tensor cấu trúc (structure tensor) của cửa sổ:

$$
G = {{ G | tex }} \qquad M = G^\top G = {{ M | tex }}
$$

$M$ đối xứng (symmetric): phần tử phía trên đường chéo bằng phần tử phía dưới. Giờ hãy coi $M$ là một ánh xạ (map) của mặt phẳng, và tìm những hướng mà nó chỉ kéo giãn: các trị riêng (eigenvalue) và vectơ riêng (eigenvector) của nó.

Ở đây có một điều mới. Vectơ riêng có độ dài nào cũng được, vì mọi bội của nó (trừ vectơ không) cũng là vectơ riêng ứng với cùng trị riêng đó. Lần này thì độ dài được định sẵn: bạn cần đưa ra các vectơ riêng **đơn vị (unit)**, tức là có độ dài 1. Muốn có một vectơ như vậy, hãy chia vectơ riêng cho độ dài của nó:

$$
\begin{bmatrix} 3 \\ 4 \end{bmatrix} \text{ có độ dài } \sqrt{3^2 + 4^2} = 5, \quad \text{nên} \quad \begin{bmatrix} 3/5 \\ 4/5 \end{bmatrix} \text{ là vectơ đơn vị dọc theo nó.}
$$

$(-\tfrac35, -\tfrac45)$ cũng là một vectơ đơn vị như thế. Nó chỉ theo chiều ngược lại, và dấu nào cũng được chấp nhận.

## Cần nộp

- Hai trị riêng của $M$, theo thứ tự nào cũng được.
- $q_1$: một vectơ riêng đơn vị ứng với trị riêng **lớn hơn**.
- $q_2$: một vectơ riêng đơn vị ứng với trị riêng **nhỏ hơn**.

Mỗi vectơ có phần tử $x$ ở ô trên và phần tử $y$ ở ô dưới, và dấu nào trong hai dấu cũng được chấp nhận. Phần tử có căn bậc hai thì cứ gõ nguyên dạng, chẳng hạn `4/sqrt(17)` hoặc `-1/sqrt(17)`. Số thập phân cũng được, nếu đúng đến bốn chữ số thập phân.
