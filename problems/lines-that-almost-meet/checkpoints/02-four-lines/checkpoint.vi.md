---
title: Bốn đường thẳng, một điểm
label_G: "$G = A^\top A$ với $A = {{ A | tex }}$, từng phần tử như khi viết trên giấy"
label_vp: "Điểm ảnh $(x, y)$ của vectơ đơn vị $p$ có $\lVert Ap \rVert$ nhỏ nhất: $x$ ở ô trên, $y$ ở ô dưới"
label_misses: "$Ap$ với vectơ đơn vị $p$ đó: bốn số, cho $l_1$ đến $l_4$ từ trên xuống dưới. Gõ căn bậc hai như `2/sqrt(31)`"
---
Một bộ dò đường thẳng (line detector) đã chạy trên một khung hình của một máy ảnh quan sát mặt đường, và nó báo về bốn vạch kẻ làn đường (lane marking):

$$
\begin{aligned} l_1 &: \quad {{ a_eqs[0] }} \\ l_2 &: \quad {{ a_eqs[1] }} \\ l_3 &: \quad {{ a_eqs[2] }} \\ l_4 &: \quad {{ a_eqs[3] }} \end{aligned}
$$

![Bốn đường thẳng của bạn trong ảnh, $y$ hướng xuống.](figure:four_lines)

Xếp bốn đường thẳng thành các hàng của một ma trận:

$$
A = {{ A | tex }}
$$

Một điểm ảnh nằm trên cả bốn đường thẳng, viết là $p = (x, y, 1)$, sẽ có $Ap = 0$. Các đường thẳng của bạn gần như gặp nhau, nhưng không điểm ảnh nào nằm trên cả bốn: $Ap = 0$ chỉ đúng với $p = 0$.

Vậy hãy lấy vectơ đơn vị $p$ làm cho $\lVert Ap \rVert$ nhỏ nhất. Nó có ba thành phần, và nó đại diện cho một điểm ảnh trong toạ độ thuần nhất (homogeneous coordinates): chia nó cho thành phần cuối, thì hai thành phần đầu là $x$ và $y$.

Ma trận $G = A^\top A$ có ba hàng, nên các trị riêng (eigenvalue) của nó là nghiệm của một phương trình bậc ba, và bạn không cần giải phương trình đó. Trị riêng nhỏ nhất của $G$ của bạn là ${{ a_lam }}$.

## Nhiệm vụ

1. Tính $G = A^\top A$.
2. Tìm vectơ đơn vị $p$ làm cho $\lVert Ap \rVert$ nhỏ nhất, và điểm ảnh mà nó đại diện.
3. Tính bốn số của $Ap$ với vectơ đơn vị đó: $p$ lệch khỏi mỗi phương trình bao nhiêu.

## Cần nộp

- $G$: ba hàng, mỗi hàng ba ô, từng phần tử như khi viết trên giấy.
- Điểm ảnh: $x$ ở ô trên, $y$ ở ô dưới. Phân số thì gõ ở dạng phân số, chẳng hạn `9/7`.
- $Ap$ với vectơ đơn vị $p$: bốn số, cho $l_1$ đến $l_4$ từ trên xuống dưới. Thành phần có căn bậc hai thì cứ gõ nguyên dạng, chẳng hạn `2/sqrt(31)`. Dấu nào cũng được, vì $p$ và $-p$ đại diện cho cùng một điểm ảnh.

<!-- hints -->
Với các điểm có nhiễu, $n$ là gì của $D^\top D$?

<!-- hint -->
Biết trị riêng rồi, hệ phương trình nào cho ra $p$?
<!-- /hints -->
