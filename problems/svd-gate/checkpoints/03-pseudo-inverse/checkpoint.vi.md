---
title: "Giả nghịch đảo: từ số đọc trở về luồng"
label_Ap: "Giả nghịch đảo $A^+$ của $A = {{ A | tex }}$: hai hàng, mỗi hàng ba ô. Các phân số rút gọn hay không đều được"
label_f: "Luồng $f = A^+ b$ với $b = {{ b | tex }}$: $u$ ở ô trên, $v$ ở ô dưới"
label_f1: "Luồng $f_1 = A_1^+ b$ của cạnh $A_1 = {{ k2.A1 | tex }}$, với cùng $b$ đó: $u$ ở ô trên, $v$ ở ô dưới"
---
Một khung hình mới đến, và ba điểm ảnh của cửa sổ thứ nhất đọc được $b$:

$$
A = {{ A | tex }} \qquad b = {{ b | tex }}
$$

![Mặt phẳng luồng. Đường thẳng $i$ chứa các luồng mà với chúng, điểm ảnh $i$ sẽ đọc được đúng $b_i$.](figure:frame_lines)

**Giả nghịch đảo (pseudo-inverse)** $M^+$ của một ma trận $M$ cho ta, với mọi $b$, một nghiệm bình phương tối thiểu (least squares) của $M\,x \approx b$: đó là vectơ $M^+ b$. Khi có nhiều nghiệm như vậy, nó cho nghiệm ngắn nhất.

Bộ theo dõi (tracker) cũng hỏi như vậy với cạnh (edge) của checkpoint 2, với cùng $b$ đó:

$$
A_1 = {{ k2.A1 | tex }}
$$

## Cần nộp

- $A^+$: hai hàng, mỗi hàng ba ô. Các phân số rút gọn hay không đều được.
- $f = A^+ b$: $u$ ở ô trên, $v$ ở ô dưới.
- $f_1 = A_1^+ b$, theo cùng thứ tự.
