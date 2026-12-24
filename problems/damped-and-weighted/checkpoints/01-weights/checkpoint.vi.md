---
title: Có điểm ảnh được tính nhiều hơn
label_N: "$A^\top W A$ cho cửa sổ của bạn, với trọng số ${{ k1.w }}$ ở điểm ảnh {{ k1.heavy_no }} và trọng số 1 ở hai điểm ảnh còn lại: hai hàng, mỗi hàng hai ô"
label_r: "$A^\top W b$ với cùng các trọng số đó: thành phần thứ nhất ở ô trên, thành phần thứ hai ở ô dưới"
label_flow: "Luồng bình phương tối thiểu có trọng số $f = (u, v)$ của cửa sổ của bạn: $u$ ở ô trên, $v$ ở ô dưới"
---
Điểm ảnh ở tâm cửa sổ nằm ngay tại điểm đang theo dõi. Một điểm ảnh bên cạnh thì có thể đã thuộc về một vật khác, chuyển động theo cách khác. Vì vậy bộ theo dõi (tracker) tin điểm ảnh ở tâm hơn, và ở bước này bạn cho nó được tính nhiều hơn. Trước hết, một điểm ảnh cho biết điều gì?

## Một điểm ảnh, một đường thẳng

Mỗi điểm ảnh có ba con số. $I_x$ cho biết độ sáng tại đó tăng nhanh đến đâu theo chiều sang phải, còn $I_y$ là theo chiều đi xuống. Hai số này hợp thành **gradient** $g = (I_x, I_y)$ của điểm ảnh. $I_t$ cho biết ở khung hình thứ hai, điểm ảnh sáng hơn bao nhiêu so với khung hình thứ nhất.

Giả sử $I_x = 5$, $I_y = 2$ và cửa sổ dời đi $(u, v)$. Lúc này điểm ảnh cho thấy thứ trước đó nằm cách nó $u$ điểm ảnh về bên trái và $v$ điểm ảnh về phía trên. Chỗ đó tối hơn $5u + 2v$, nên $I_t = -(5u + 2v)$. Tương tự, điểm ảnh nào cũng cho phương trình

$$
I_x\,u + I_y\,v = -I_t
$$

Trong mặt phẳng của mọi luồng (flow), phương trình này là một đường thẳng, và mọi luồng nằm trên đó đều giải thích điểm ảnh tốt như nhau.

## Ba điểm ảnh của bạn

{% for q in k1.pixels -%}
- điểm ảnh {{ q.no }}: $I_x = {{ q.ix }}$, $I_y = {{ q.iy }}$, $I_t = {{ q.it }}$, nên ${{ q.eq }}${{ ";" if not loop.last else "." }}
{% endfor %}
![Ba đường thẳng của cửa sổ của bạn trong mặt phẳng luồng, mỗi đường mang số của điểm ảnh của nó. Đường đậm là của điểm ảnh {{ k1.heavy_no }}. Không điểm nào nằm trên cả ba đường.](figure:corner_heavy)

$I_t$ nào cũng có nhiễu, nên không luồng nào thoả mãn cả ba phương trình. Hãy viết chúng thành $A\,f \approx b$. Hàng $i$ của $A$ là gradient của điểm ảnh $i$, và $b_i$ là $-I_t$ của nó:

$$
A = {{ k1.A | tex }} \qquad b = {{ k1.b | tex }}
$$

Bình phương tối thiểu (least squares) thông thường giải hệ phương trình chuẩn (normal equations) $A^\top A\,f = A^\top b$. Nó coi ba điểm ảnh như nhau.

<!-- page -->

## Tính một điểm ảnh hai lần

Điểm ảnh {{ k1.heavy_no }} là tâm cửa sổ của bạn, nên phương trình của nó cần **được tính nhiều hơn** trong phép khớp. Làm sao để một phương trình được tính hai lần? Viết nó ra hai lần.

![Một ví dụ, cửa sổ với các phương trình $u = 2$, $v = 1$ và $u + v = 5$: các gradient ở bên trái vạch, $b$ ở bên phải. Để tính điểm ảnh 3 hai lần, hàng của nó được viết hai lần.](figure:twice_cells)

Hệ dài hơn này được giải bằng bình phương tối thiểu thông thường. Mỗi phần tử của $A^\top A$ và của $A^\top b$ là một tổng, trong đó mỗi hàng góp một số hạng, và hàng được viết hai lần thì góp hai lần. Vì vậy bạn không cần đến hệ dài hơn. Chỉ cần nhân số hạng của điểm ảnh $i$ với **trọng số (weight)** $w_i$ của nó, ở cả hai vế:

$$
A^\top W A = \sum_i w_i\,g_i\,g_i^\top \qquad A^\top W b = \sum_i w_i\,b_i\,g_i
$$

Ở đây $W$ là ma trận có các trọng số trên đường chéo, và $g_i$ là gradient của điểm ảnh $i$ viết thành cột. Luồng có trọng số là nghiệm của

$$
A^\top W A\,f = A^\top W b
$$

Nó làm cho $\sum_i w_i\,e_i^2$ nhỏ nhất có thể, trong đó $e = b - A\,f$ là các phần dư (leftover), tức giá trị đo được trừ đi giá trị khớp.

Trong ví dụ, số hạng của điểm ảnh 3 là một ma trận gồm bốn số 1 ở vế trái, và là $5 \cdot (1, 1)$ ở vế phải. Tính nó hai lần là cộng thêm mỗi số hạng đó một lần nữa:

$$
A^\top A = \begin{bmatrix} 2 & 1 \\ 1 & 2 \end{bmatrix} \qquad A^\top b = \begin{bmatrix} 7 \\ 6 \end{bmatrix} \qquad f = \begin{bmatrix} \tfrac{8}{3} \\[0.35em] \tfrac{5}{3} \end{bmatrix}
$$

$$
A^\top W A = \begin{bmatrix} 3 & 2 \\ 2 & 3 \end{bmatrix} \qquad A^\top W b = \begin{bmatrix} 12 \\ 11 \end{bmatrix} \qquad f = \begin{bmatrix} \tfrac{14}{5} \\[0.35em] \tfrac{9}{5} \end{bmatrix}
$$

## Cần nộp

Trong cửa sổ của bạn, điểm ảnh {{ k1.heavy_no }} được tính {{ k1.times }}: trọng số của nó là ${{ k1.w }}$. Hai điểm ảnh còn lại có trọng số 1.

- $A^\top W A$, từng phần tử như khi bạn viết trên giấy.
- $A^\top W b$: thành phần thứ nhất ở ô trên.
- Luồng bình phương tối thiểu có trọng số $f$: $u$ ở ô trên, $v$ ở ô dưới.
