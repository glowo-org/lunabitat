---
title: "Phép lặp luỹ thừa: hai bước về phía trị riêng lớn nhất"
label_z2: "$z_2$, vectơ sau hai bước của phép lặp luỹ thừa trên $M = {{ M | tex }}$ từ $z_0 = (1, 0)$, hoặc một bội bất kỳ của nó: phần tử $x$ ở ô trên"
label_rq: "Thương Rayleigh $r(z_2) = \dfrac{z_2 \cdot M z_2}{z_2 \cdot z_2}$ của vectơ đó: một số; có thể gõ một biểu thức, chẳng hạn (5*7 + 2*3)/(5^2 + 2^2)"
---
Hãy lấy lại ma trận $M$ của checkpoint 3:

$$
M = {{ M | tex }}
$$

Làm hai bước của **phép lặp luỹ thừa (power iteration)** trên nó, bắt đầu từ $z_0 = (1, 0)$. Gọi các kết quả là $z_1$ và $z_2$.

![$z_0$ của bạn và hướng của $z_1$, vectơ sau một bước. Cả hai mũi tên được vẽ với độ dài 1.](figure:first_step)

**Thương Rayleigh (Rayleigh quotient)** của một vectơ $z$, khác vectơ không, là số

$$
r(z) = \frac{z \cdot Mz}{z \cdot z}
$$

## Cần nộp

- $z_2$, vectơ sau hai bước, hoặc một bội bất kỳ của nó: phần tử $x$ ở ô trên.
- $r(z_2)$, chính xác. Bạn có thể để biểu mẫu tính hộ một biểu thức như `(5*7 + 2*3)/(5^2 + 2^2)`. Trị riêng (eigenvalue) lớn nhất của $M$ là một số khác, và không được chấp nhận.
