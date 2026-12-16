## Đặt cạnh nhau, không chồng lên nhau

$$
B = {{ B | tex }}
$$

Trước hết hãy tìm thứ mà trang không cho bạn: $e_2$ rơi vào đâu. Điểm $(1, 1)$ là $e_1 + e_2$, nên nó rơi vào tổng của hai điểm rơi. Trừ đi điểm bạn đã biết: $e_2$ rơi vào $({{ corner_far | join(", ") }}) - ({{ b1 | join(", ") }}) = ({{ b2 | join(", ") }})$.

Giờ đặt hai điểm rơi **cạnh nhau**. Chỗ $e_1$ rơi vào là cột thứ nhất, và chỗ $e_2$ rơi vào là cột thứ hai. Checkpoint 1 cho bạn biết vì sao: $B e_1$ luôn là cột thứ nhất của $B$. Từ đó bạn có một phép thử cho mọi ma trận bạn dựng: tính $B e_1$ và kiểm tra xem nó có rơi đúng chỗ không.

Lỗi dễ mắc là viết mỗi điểm rơi thành một hàng, như cách bạn viết một điểm, rồi chồng hai hàng lên nhau:

$$
{{ B_rows | tex }}
$$

Bốn con số vẫn thế, nhưng ánh xạ thì khác. Ma trận này đưa $e_1$ tới cột thứ nhất của chính nó, $({{ b1[0] }}, {{ b2[0] }})$, chứ không phải $({{ b1 | join(", ") }})$.

![Phép thử với $e_1$. Xanh dương: chỗ ánh xạ của bạn đưa $e_1$ tới. Đỏ, nét đứt: chỗ ma trận chồng hàng đưa nó tới.](figure:stacked_rows)

Đây là lỗi phổ biến nhất với ma trận, và phép thử với $e_1$ lần nào cũng bắt được nó. Lỗi thứ hai là dùng điểm rơi của $(1, 1)$ làm cột thứ hai. Phép thử với $e_2$ bắt được lỗi này: ma trận như vậy đưa $e_2$ tới $({{ corner_far | join(", ") }})$, nhưng đó là chỗ $e_1 + e_2$ rơi vào.

## Ánh xạ làm gì với tờ giấy

Nhìn vào ô vuông đơn vị. Các đỉnh của nó là $(0, 0)$, $(1, 0)$, $(1, 1)$ và $(0, 1)$. Chúng rơi vào $(0, 0)$, $({{ b1 | join(", ") }})$, $({{ corner_far | join(", ") }})$ và $({{ b2 | join(", ") }})$: một hình bình hành. Hai cạnh xuất phát từ gốc toạ độ của nó là các cột của $B$. Mọi ô vuông khác của lưới đều trở thành một bản sao của hình bình hành này.

Điểm của bạn là $Q = {{ Q_on_basis }}$. Trên tờ giấy đã di chuyển, nó đi cùng một đường, dọc theo các cạnh của hình bình hành:

$$
B\,Q = {{ Q_on_columns }} = {{ landing | tex }}
$$

![Trái: ô vuông đơn vị và đường đi tới $Q$. Phải: ô vuông đã thành hình bình hành, và cũng đường đi đó dọc theo hai cạnh của nó kết thúc tại chỗ $Q$ rơi vào.](figure:parallelogram_walk)
{% if thin_b %}
Hai cột của bạn gần như nằm trên một đường thẳng, nên ánh xạ của bạn ép dẹt tờ giấy: hình bình hành rất mỏng. Một bài sau, *Undoing a Warp*, đo xem một ánh xạ ép dẹt đến mức nào.
{% endif %}
## Mọi ánh xạ tuyến tính đều có ma trận

Ánh xạ của bạn không có gì đặc biệt. Lấy bất kỳ ánh xạ tuyến tính nào của mặt phẳng. Tìm chỗ nó đưa $e_1$ và $e_2$ tới, rồi đặt hai điểm rơi cạnh nhau: đó là ma trận của nó. Một phép quay (rotation) một góc nào đó, một phép đối xứng gương (reflection), một phép trượt (shear): mỗi cái là một ma trận hai hàng hai cột, và bạn tìm được nó theo cách này. Không có công thức nào phải nhớ. Các bài tiếp theo làm đúng như vậy.

## Tiếp theo

Đến giờ bạn mới đọc cột. Ma trận còn có hàng, và hàng trả lời một câu hỏi khác. Ma trận tiếp theo nằm trong một chiếc máy ảnh, và nó có ba hàng ba cột.
