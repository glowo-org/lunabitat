---
title: Có điểm ảnh được tính nhiều hơn
label_N: "$A^\top W A$ cho cửa sổ của bạn, với trọng số ${{ k1.w }}$ ở điểm ảnh {{ k1.heavy_no }} và trọng số 1 ở hai điểm ảnh còn lại: hai hàng, mỗi hàng hai ô"
label_r: "$A^\top W b$ với cùng các trọng số đó: phần tử thứ nhất ở ô trên, phần tử thứ hai ở ô dưới"
label_flow: "Luồng bình phương tối thiểu có trọng số $f = (u, v)$ của cửa sổ của bạn: $u$ ở ô trên, $v$ ở ô dưới"
---
## Một điểm ảnh, một đường thẳng

Một cửa sổ của khung hình thứ nhất đã chuyển tới một chỗ mới ở khung hình thứ hai. Nó đi bao xa? Trước hết hãy hỏi một điểm ảnh.

Giả sử quanh điểm ảnh này, độ sáng tăng 5 khi đi sang phải một điểm ảnh, và tăng 2 khi đi xuống một điểm ảnh: $I_x = 5$ và $I_y = 2$. Giờ hoạ tiết di chuyển một đoạn $(u, v)$. Sau khi di chuyển, điểm ảnh cho thấy thứ trước đó nằm cách nó $u$ điểm ảnh về bên trái và $v$ điểm ảnh về phía trên. Chỗ đó tối hơn một lượng $5u + 2v$. Vì vậy điểm ảnh tối đi đúng chừng ấy:

$$
I_t = -(I_x\,u + I_y\,v)
$$

Giả sử ở khung hình thứ hai điểm ảnh tối đi 10, tức $I_t = -10$. Khi đó luồng (flow) phải thoả $5u + 2v = 10$.

![Các luồng mà điểm ảnh của ví dụ chấp nhận là các điểm của đường thẳng $5u + 2v = 10$. Ba luồng trong số đó được vẽ thành mũi tên. Hãy nhớ rằng $v$ tăng khi đi xuống.](figure:one_line)

Đó là một phương trình cho hai ẩn. Trong mặt phẳng của mọi luồng, nó là một đường thẳng. Mọi luồng trên đường thẳng đều giải thích điểm ảnh này tốt như nhau, và một điểm ảnh không thể nói luồng nào trong số đó là đúng.

## Ba điểm ảnh

Vì vậy bộ theo dõi hỏi mọi điểm ảnh của cửa sổ. Cửa sổ của bạn có ba điểm ảnh:

{% for q in k1.pixels -%}
- điểm ảnh {{ q.no }}: $I_x = {{ q.ix }}$, $I_y = {{ q.iy }}$, $I_t = {{ q.it }}$, nên ${{ q.eq }}${{ ";" if not loop.last else "." }}
{% endfor %}
![Ba đường thẳng của cửa sổ của bạn trong mặt phẳng luồng, mỗi đường mang số của điểm ảnh của nó. Đường đậm thuộc về điểm ảnh {{ k1.heavy_no }}. Không điểm nào nằm trên cả ba đường.](figure:corner_heavy)

Ba phương trình cho hai ẩn, và nhiễu trong mọi $I_t$: không luồng nào thoả cả ba. Bạn đã biết phải làm gì. Viết các phương trình thành $A\,f \approx b$, mỗi điểm ảnh một hàng:

$$
A = {{ k1.A | tex }} \qquad b = {{ k1.b | tex }}
$$

Bình phương tối thiểu (least squares) thường giờ sẽ giải hệ phương trình chuẩn (normal equations) $A^\top A\,f = A^\top b$. Nó đối xử với ba điểm ảnh như nhau.

<!-- page -->

## Tính một điểm ảnh hai lần

Bộ theo dõi không muốn đối xử với chúng như nhau. Điểm ảnh {{ k1.heavy_no }} là tâm cửa sổ của bạn, điểm ảnh nằm ngay tại điểm đang theo dõi. Hai điểm ảnh còn lại là hàng xóm. Một hàng xóm có thể đã nằm trên một vật khác, và vật đó chuyển động khác đi. Vì vậy bộ theo dõi tin điểm ảnh ở tâm hơn, và muốn phương trình của nó **được tính nhiều hơn** trong phép khớp.

Làm sao để một phương trình được tính hai lần? Viết nó ra hai lần.

![Cửa sổ của ví dụ bên dưới, viết thành một hệ: các gradient ở bên trái vạch, $b$ ở bên phải. Để tính điểm ảnh 3 hai lần, hàng của nó được viết hai lần. Kết quả là một bài toán bình phương tối thiểu thường có bốn phương trình.](figure:twice_cells)

Không có gì khác thay đổi: hệ dài hơn được giải bằng bình phương tối thiểu thường. Giờ hãy nhìn xem hệ phương trình chuẩn của nó chứa gì. Mỗi phần tử của $A^\top A$ và của $A^\top b$ là một tổng, mỗi hàng góp một số hạng. Hàng được viết hai lần góp số hạng của nó hai lần. Vì vậy bạn không cần hệ dài hơn. Bạn chỉ cần nhân các số hạng của điểm ảnh đó với 2.

Cách này dùng được cho mọi trọng số (weight). Cho điểm ảnh $i$ trọng số $w_i$, và đặt các trọng số lên đường chéo của một ma trận $W$. Khi đó

$$
A^\top W A\,f = A^\top W b
$$

Nói bằng lời: lập các tổng của hệ phương trình chuẩn như mọi khi, nhưng nhân số hạng của điểm ảnh $i$ với $w_i$, **ở cả hai vế**:

$$
A^\top W A = \sum_i w_i\,g_i\,g_i^\top \qquad A^\top W b = \sum_i w_i\,b_i\,g_i
$$

Ở đây $g_i$ là gradient của điểm ảnh $i$, viết thành cột. Luồng giải hệ này làm cho tổng bình phương có trọng số của các phần dư (leftover), $\sum_i w_i\,e_i^2$, nhỏ nhất có thể. Một phần dư ở điểm ảnh có trọng số lớn phải trả giá đắt hơn, nên phép khớp giữ cho nó nhỏ hơn.

## Ví dụ

Lấy một cửa sổ có các gradient $(1, 0)$, $(0, 1)$ và $(1, 1)$, và có $b = (2, 1, 5)$. Ba phương trình của nó là $u = 2$, $v = 1$ và $u + v = 5$. Với mọi trọng số bằng 1:

$$
A^\top A = \begin{bmatrix} 2 & 1 \\ 1 & 2 \end{bmatrix} \qquad A^\top b = \begin{bmatrix} 7 \\ 6 \end{bmatrix} \qquad f = \begin{bmatrix} \tfrac{8}{3} \\[0.35em] \tfrac{5}{3} \end{bmatrix}
$$

Giờ tính điểm ảnh 3 hai lần. Gradient của nó là $(1, 1)$, nên số hạng của nó trong $A^\top A$ là một ma trận gồm bốn số 1, và số hạng của nó trong $A^\top b$ là $5 \cdot (1, 1)$. Cộng mỗi số hạng thêm một lần nữa:

$$
A^\top W A = \begin{bmatrix} 3 & 2 \\ 2 & 3 \end{bmatrix} \qquad A^\top W b = \begin{bmatrix} 12 \\ 11 \end{bmatrix} \qquad f = \begin{bmatrix} \tfrac{14}{5} \\[0.35em] \tfrac{9}{5} \end{bmatrix}
$$

![Ví dụ trong mặt phẳng luồng. Vòng tròn rỗng là luồng khi mọi trọng số bằng 1. Chấm tròn là luồng khi điểm ảnh 3, đường đậm, được tính hai lần. Đường xanh lá mảnh cho thấy luồng đi đâu khi trọng số đó tiếp tục tăng.](figure:weight_example)

Luồng đã dịch về phía đường thẳng của điểm ảnh 3. Hãy kiểm tra bằng phần dư của điểm ảnh đó, $5 - (u + v)$: trước đó nó là $\tfrac{2}{3}$, giờ nó là $\tfrac{2}{5}$.

## Nhiệm vụ

Trong cửa sổ của bạn, điểm ảnh {{ k1.heavy_no }} được tính {{ k1.times }}: trọng số của nó là ${{ k1.w }}$. Hai điểm ảnh còn lại có trọng số 1.

1. Tính ma trận $A^\top W A$.
2. Tính vectơ $A^\top W b$.
3. Giải để tìm luồng bình phương tối thiểu có trọng số $f = (u, v)$.

## Cần nộp

- $A^\top W A$: hai hàng, mỗi hàng hai ô, từng phần tử như khi bạn viết trên giấy.
- $A^\top W b$: phần tử thứ nhất ở ô trên.
- Luồng: $u$ ở ô trên, $v$ ở ô dưới. Gõ phân số ở dạng phân số, chẳng hạn `-9/11`. Đừng làm tròn.

Checkpoint được chấp nhận khi cả ba đều đúng. Biểu mẫu chấm riêng từng phần, nên bạn thấy được mình sai ở đâu.
