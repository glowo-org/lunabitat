---
title: Từ ba bước tới ma trận
label_B: "Ma trận $B$ của phép biến dạng gồm ba bước: đầu tiên $v_1 = \frac{1}{ {{ b_root_v }} }{{ b_v1_pair }}$ tới $e_1$ và $v_2 = \frac{1}{ {{ b_root_v }} }{{ b_v2_pair }}$ tới $e_2$; rồi kéo giãn với hệ số ${{ b_s1 }}$ dọc theo $x$ và ${{ b_s2 }}$ dọc theo $y$; rồi $e_1$ tới $u_1 = \frac{1}{ {{ b_root_u }} }{{ b_u1_pair }}$ và $e_2$ tới $u_2 = \frac{1}{ {{ b_root_u }} }{{ b_u2_pair }}$. Từng phần tử, là số nguyên"
---
Phép biến dạng (warp) thứ hai, $B$, đến với bạn dưới một dạng khác. Bạn không được cho bốn con số của nó. Bạn chỉ được biết nó làm gì với một mảnh ảnh (patch), qua ba bước:

1. **Một phép quay.** Mảnh ảnh được quay quanh tâm của nó sao cho $v_1$ rơi vào $e_1 = (1, 0)$ và $v_2$ rơi vào $e_2 = (0, 1)$:

$$
v_1 = {{ b_v1_tex }} \qquad v_2 = {{ b_v2_tex }}
$$

2. **Một phép kéo giãn dọc theo các trục.** Mọi thứ dài gấp ${{ b_s1 }}$ lần dọc theo trục $x$, và {% if b_s2 == 1 %}giữ nguyên độ dài{% else %}gấp ${{ b_s2 }}$ lần{% endif %} dọc theo trục $y$.

3. **{% if b_flip %}Một phép quay kèm phép lật (flip){% else %}Một phép quay{% endif %}.** Mảnh ảnh được quay{% if b_flip %} và lật ngược{% endif %} sao cho $e_1$ rơi vào $u_1$ và $e_2$ rơi vào $u_2$:

$$
u_1 = {{ b_u1_tex }} \qquad u_2 = {{ b_u2_tex }}
$$

![Ba bước. 1: $v_1$ (xanh lá) và $v_2$ (tím), mà bước thứ nhất đưa về các trục. 2: phép kéo giãn dọc theo các trục. 3: $u_1$ (xanh lá) và $u_2$ (tím), nơi bước cuối đưa $e_1$ và $e_2$ tới. Mỗi hình chỉ cho thấy riêng một bước.](figure:three_steps)

$v_1$ và $v_2$ là hai vectơ đơn vị vuông góc với nhau, $u_1$ và $u_2$ cũng vậy.{% if b_flip %} Không phép quay nào một mình đưa được $e_1$ tới $u_1$ và $e_2$ tới $u_2$ của bạn: vì thế mới có phép lật.{% endif %}

## Nhiệm vụ

Viết ma trận $B$ của cả phép biến dạng: ma trận sao cho $Bx$ là nơi bước $x$ kết thúc sau ba bước trên, với mọi $x$.

## Cần nộp

$B$: hai hàng, mỗi hàng hai ô, từng phần tử như khi viết trên giấy. Cả bốn phần tử đều là số nguyên: các căn bậc hai triệt tiêu nhau.

<!-- hints -->
Sau cả ba bước, $v_1$ kết thúc ở đâu?

<!-- hint -->
Trong $e_1$ có bao nhiêu $v_1$ và bao nhiêu $v_2$?
<!-- /hints -->
