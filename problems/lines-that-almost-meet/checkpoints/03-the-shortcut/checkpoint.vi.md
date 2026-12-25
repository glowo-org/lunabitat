---
title: Lối tắt thất bại
label_vp_fixed: "Điểm ảnh $(x, y)$ làm cho $\lVert A\,(x, y, 1) \rVert$ nhỏ nhất, với $A = {{ A | tex }}$: $x$ ở ô trên, $y$ ở ô dưới"
label_p_far: "Vectơ đơn vị $p$ làm cho $\lVert Bp \rVert$ nhỏ nhất, với $B = {{ B | tex }}$: ba thành phần từ trên xuống dưới. Gõ căn bậc hai như `2/sqrt(31)`"
---
Một điểm ảnh là $(x, y, 1)$. Vậy bạn có thể viết số 1 vào ẩn ngay từ đầu. Khi đó chỉ còn $x$ và $y$ là ẩn, và mỗi đường thẳng cho một phương trình bình thường:

$$
a_i\,x + b_i\,y = -c_i
$$

Bốn phương trình cho hai ẩn: đó là phép [bình phương tối thiểu (least squares)](concept:least-squares) của bài *The Line Nobody Is On*. Nó không cần trị riêng (eigenvalue), cũng không cần vectơ đơn vị. Nhiều chương trình đi lối tắt này.

## Lại bốn đường thẳng của bạn

$$
A = {{ A | tex }}, \qquad G = A^\top A = {{ a_G | tex }}
$$

Với vectơ đơn vị, bạn đã tìm được điểm ảnh ${{ a_vp_tex }}$. Bây giờ hãy tìm điểm ảnh của lối tắt: $(x, y)$ làm cho $\lVert A\,(x, y, 1) \rVert$ nhỏ nhất.

## Bốn đường thẳng khác

Một máy ảnh thứ hai treo trên cầu và nhìn thẳng xuống cùng con đường đó. Bộ dò của nó báo về bốn vạch kẻ này:

$$
\begin{aligned} l_1 &: \quad {{ b_eqs[0] }} \\ l_2 &: \quad {{ b_eqs[1] }} \\ l_3 &: \quad {{ b_eqs[2] }} \\ l_4 &: \quad {{ b_eqs[3] }} \end{aligned}
$$

![Bốn đường thẳng của máy ảnh thứ hai trong ảnh của nó, $y$ hướng xuống.](figure:far_lines)

Ma trận của chúng là $B$. Tích $B^\top B$ đã được tính sẵn cho bạn, và trị riêng nhỏ nhất của nó là ${{ b_lam }}$:

$$
B = {{ B | tex }}, \qquad B^\top B = {{ b_H | tex }}
$$

## Nhiệm vụ

1. Với $A$: tìm điểm ảnh $(x, y)$ làm cho $\lVert A\,(x, y, 1) \rVert$ nhỏ nhất, bằng bình phương tối thiểu thông thường.
2. Với $B$: tìm vectơ đơn vị $p$ làm cho $\lVert Bp \rVert$ nhỏ nhất, như bạn đã làm với $A$ ở checkpoint 2.

## Cần nộp

- Điểm ảnh của lối tắt với $A$: $x$ ở ô trên, $y$ ở ô dưới. Phân số thì gõ ở dạng phân số, chẳng hạn `9/7`.
- Vectơ đơn vị với $B$: ba thành phần từ trên xuống dưới. Dấu nào cũng được. Thành phần có căn bậc hai thì cứ gõ nguyên dạng, chẳng hạn `2/sqrt(31)`.

<!-- hints -->
Với $B$: cứ để cả ba thành phần của $p$ là ẩn.

<!-- hint -->
Trong hệ của bạn, chỉ hai hàng đầu thì chưa đủ.
<!-- /hints -->
