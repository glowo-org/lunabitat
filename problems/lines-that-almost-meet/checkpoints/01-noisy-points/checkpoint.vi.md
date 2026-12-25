---
title: Một đường thẳng qua các điểm có nhiễu
label_line: "Đường thẳng có tổng bình phương khoảng cách tới bốn điểm của bạn nhỏ nhất, viết là $(a, b, c)$ với $a^2 + b^2 = 1$: $a$ ở ô trên cùng, $c$ ở ô dưới cùng. Gõ căn bậc hai như `2/sqrt(31)`"
label_sums: "Tổng bình phương khoảng cách từ bốn điểm của bạn, xét mọi đường thẳng qua $\bar P$: giá trị nhỏ nhất ở ô trên, giá trị lớn nhất ở ô dưới"
---
Hãy bắt đầu với một trường hợp nhỏ hơn của cùng câu hỏi đó, khi ẩn chỉ có hai thành phần. Một bộ dò cạnh (edge detector) đã đánh dấu bốn điểm ảnh dọc theo một vạch kẻ làn đường (lane marking):

$$
P_1 = ({{ pts[0] | join(', ') }}), \quad P_2 = ({{ pts[1] | join(', ') }}), \quad P_3 = ({{ pts[2] | join(', ') }}), \quad P_4 = ({{ pts[3] | join(', ') }})
$$

![Bốn điểm cạnh của bạn trong ảnh, $y$ hướng xuống. Điểm rỗng là trọng tâm $\bar P$ của chúng.](figure:edge_points)

Vạch kẻ thẳng, nên đúng ra bốn điểm phải nằm trên một đường thẳng. Chúng gần như vậy. *The Line Nobody Is On* đo xem một điểm cách đường thẳng bao xa dọc theo cột của nó. Ở đây bạn đo chính **khoảng cách**, vuông góc với đường thẳng. Cách đo này coi $x$ và $y$ như nhau, và dùng được cho vạch kẻ chạy theo bất kỳ hướng nào, kể cả thẳng đứng từ trên xuống dưới bức ảnh.

## Viết đường thẳng bằng pháp tuyến đơn vị

Viết đường thẳng là $ax + by + c = 0$ với $a^2 + b^2 = 1$. Khi đó $n = (a, b)$ là một vectơ đơn vị vuông góc với đường thẳng, gọi là **pháp tuyến đơn vị (unit normal)** của nó. Và với một điểm ảnh $(x, y)$ bất kỳ, số $ax + by + c$ là khoảng cách từ điểm ảnh đó tới đường thẳng, có kèm dấu: dương ở phía mà $n$ chỉ tới, âm ở phía bên kia.

![Đường thẳng $\left(\tfrac{5}{13}, \tfrac{12}{13}, -6\right)$ và pháp tuyến đơn vị $n$ của nó. Với điểm ảnh $(4, 7)$: $\tfrac{5}{13} \cdot 4 + \tfrac{12}{13} \cdot 7 - 6 = 2$. Với điểm ảnh $(1, 5)$, tổng này là $-1$.](figure:signed_distance)

## Các điểm của bạn

Bạn được dùng một điều có sẵn: đường thẳng có tổng bình phương khoảng cách nhỏ nhất đi qua **trọng tâm (centroid)** của các điểm, tức điểm có toạ độ là trung bình của các $x$ và trung bình của các $y$. Trọng tâm của bạn là $\bar P = ({{ e_C | join(', ') }})$. Vậy hãy đo mỗi điểm từ đó:

$$
d_i = P_i - \bar P
$$

Với một đường thẳng qua $\bar P$ có pháp tuyến đơn vị $n$, khoảng cách của $P_i$ khi đó là $n \cdot d_i$. Xếp bốn vectơ $d_i$ thành các hàng của ma trận $D$, và vectơ $Dn$ chứa cả bốn khoảng cách.

Một đường thẳng qua cả bốn điểm sẽ có $Dn = 0$. Với các điểm của bạn, điều đó chỉ xảy ra khi $n = (0, 0)$, mà vectơ này không chỉ hướng nào cả.

## Nhiệm vụ

1. Tìm đường thẳng có tổng bình phương khoảng cách tới bốn điểm của bạn nhỏ nhất.
2. Xoay một đường thẳng quanh $\bar P$ thì tổng đó thay đổi. Tìm giá trị nhỏ nhất và giá trị lớn nhất của nó.

## Cần nộp

- Đường thẳng, viết là $(a, b, c)$ với $a^2 + b^2 = 1$, theo toạ độ của bức ảnh: $a$ ở ô trên cùng, $c$ ở ô dưới cùng. Dấu nào cũng được, vì $(a, b, c)$ và $(-a, -b, -c)$ là cùng một đường thẳng. Thành phần có căn bậc hai thì cứ gõ nguyên dạng, chẳng hạn `2/sqrt(31)` hay `-45/sqrt(31)`.
- Tổng của bốn bình phương khoảng cách, xét mọi đường thẳng qua $\bar P$: giá trị nhỏ nhất ở ô trên, giá trị lớn nhất ở ô dưới.

<!-- hints -->
$D$ làm gì với đường tròn gồm các vectơ đơn vị $n$?

<!-- hint -->
Ma trận $2 \times 2$ nào cho biết mọi $\lVert Dn \rVert$?
<!-- /hints -->
