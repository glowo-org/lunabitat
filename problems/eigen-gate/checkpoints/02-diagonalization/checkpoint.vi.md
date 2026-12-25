---
title: "Chéo hoá: vài khung hình sau"
label_c: "Toạ độ $c$ của $x_0 = ({{ x0 | join(', ') }})$ trong cơ sở $v_1 = ({{ sh.v1 | join(', ') }})$, $v_2 = ({{ sh.v2 | join(', ') }})$, sao cho $x_0 = c_1 v_1 + c_2 v_2$: $c_1$ ở ô trên, $c_2$ ở ô dưới"
label_xn: "Góc của mảnh ảnh ở khung hình {{ n }}, $x_{ {{ n }} } = U^{ {{ n }} } x_0$, với ma trận $U$ có $\mu_1 = {{ sh.m1 }}$ ứng với $v_1$ và $\mu_2 = {{ sh.m2 }}$ ứng với $v_2$: phần tử $x$ ở ô trên"
---
Về sau trong video, máy ảnh chuyển động theo một kiểu khác, và mảnh ảnh (patch) bị biến dạng bởi một ma trận khác, $U$. Nó giữ nguyên hai đường thẳng của $W$, nhưng với các trị riêng (eigenvalue) khác, $U v_1 = \mu_1 v_1$ và $U v_2 = \mu_2 v_2$:

$$
\mu_1 = {{ sh.m1 }}, \ v_1 = {{ sh.v1 | tex }} \qquad\qquad \mu_2 = {{ sh.m2 }}, \ v_2 = {{ sh.v2 | tex }}
$$

Hãy đếm lại các khung hình từ đây. Ở khung hình 0, một góc của mảnh ảnh nằm tại $x_0 = ({{ x0 | join(', ') }})$. Mỗi khung hình lại dời nó đi: $x_1 = U x_0$, rồi $x_2 = U x_1$, và cứ thế tiếp tục.

![Mảnh ảnh ở khung hình 0, với góc $x_0$ của nó.](figure:your_corner)

## Cần nộp

- **Toạ độ** $c$ của $x_0$ trong cơ sở (basis) gồm $v_1$ và $v_2$ ở trên, tức hai số thoả $x_0 = c_1 v_1 + c_2 v_2$: $c_1$ ở ô trên, $c_2$ ở ô dưới.
- Góc đó ở khung hình {{ n }}, $x_{ {{ n }} } = U^{ {{ n }} } x_0$: phần tử $x$ ở ô trên.
