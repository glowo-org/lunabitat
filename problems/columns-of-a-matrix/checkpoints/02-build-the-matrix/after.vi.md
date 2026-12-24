## Đặt các điểm rơi cạnh nhau

Các cột của $B$ là nơi $e_1$ và $e_2$ rơi tới. Đề đã cho cột thứ nhất. Để tìm cột thứ hai, hãy nhìn điểm $(1, 1)$: nó là $e_1 + e_2$, nên nó rơi tới tổng của hai điểm rơi. Trừ đi điểm rơi bạn đã biết, bạn được nơi $e_2$ rơi tới:

$$
({{ corner_far | join(", ") }}) - ({{ b1 | join(", ") }}) = ({{ b2 | join(", ") }})
$$

Đặt hai điểm rơi cạnh nhau, bạn có ma trận. Điểm $Q = {{ Q_on_basis }}$ vẫn đi đường cũ, giờ là dọc theo hai cột đó:

$$
B = {{ B | tex }} \qquad \qquad B\,Q = {{ Q_on_columns }} = {{ landing | tex }}
$$

Ánh xạ của bạn không có gì đặc biệt. Mọi ánh xạ giữ nguyên gốc toạ độ và giữ cho các đường lưới thẳng, song song và cách đều nhau đều có ma trận, và bạn tìm ra nó chỉ bằng cách hỏi một câu hai lần: $e_1$ rơi tới đâu, và $e_2$ rơi tới đâu?

## Phép thử với $e_1$

Lỗi hay gặp nhất là viết mỗi điểm rơi thành một hàng, như cách bạn viết một điểm, rồi xếp hàng này dưới hàng kia:

$$
{{ B_rows | tex }}
$$

Bốn con số vẫn thế, nhưng ánh xạ đã khác. Ma trận này đưa $e_1$ tới cột thứ nhất của chính nó, $({{ b1[0] }}, {{ b2[0] }})$, chứ không phải tới $({{ b1 | join(", ") }})$.

![Xanh dương: nơi ánh xạ của bạn đưa $e_1$ tới. Đỏ, nét đứt: nơi ma trận viết các điểm rơi thành hàng đưa nó tới.](figure:stacked_rows)

Vì vậy, dựng được ma trận nào bạn cũng nên thử lại: cột thứ nhất của nó có đúng là nơi $e_1$ phải rơi tới không?

## Tiếp theo

Đến giờ bạn mới chỉ đọc các cột. Ma trận còn có các hàng, và chúng trả lời một câu hỏi khác. Ma trận tiếp theo nằm trong một chiếc máy ảnh.
