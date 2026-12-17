---
title: "Tích vô hướng: một góc"
label_angle: "Góc của tam giác tại đỉnh ${{ angle_at }}$, tính bằng độ, với $A = ({{ A | join(', ') }})$, $B = ({{ B | join(', ') }})$ và $C = ({{ C | join(', ') }})$"
---
Vẫn tam giác đó:

$$
A = ({{ A | join(', ') }}) \qquad B = ({{ B | join(', ') }}) \qquad C = ({{ C | join(', ') }})
$$

![Cung xanh lục đánh dấu góc tại ${{ angle_at }}$. Hình vẽ không gian làm sai lệch độ lớn của các góc, nên đừng đo nó: hãy tính nó.](figure:angle_givens)

## Cần nộp

Góc của tam giác tại đỉnh ${{ angle_at }}$: góc giữa hai cạnh gặp nhau tại ${{ angle_at }}$, phía trong tam giác. Hãy cho nó **bằng độ**, là một số nằm giữa $0$ và $180$.

Đó không phải là một số tròn.
