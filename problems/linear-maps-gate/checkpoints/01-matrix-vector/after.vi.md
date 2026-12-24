## Hai điểm của bạn xác định cả ánh xạ

Từ hai điểm đề cho, bạn dựng được $e_1 = (1, 0)$ và $e_2 = (0, 1)$:

$$
e_1 = {{ show.e1_on }} \qquad e_2 = {{ show.e2_on }}
$$

Ánh xạ tuyến tính giữ nguyên những tổ hợp như vậy. Vì thế, chỉ cần thay mỗi điểm bằng nơi nó rơi tới, bạn biết ngay $e_1$ và $e_2$ rơi vào đâu:

$$
A e_1 = {{ show.e1_lands }} \qquad A e_2 = {{ show.e2_lands }}
$$

![Hình vuông đơn vị, và hình bình hành mà $A$ biến nó thành.](figure:columns_of_A)

Hai điểm rơi này là hai cột của $A$, và mọi điểm khác đi theo chúng. Góc của mảnh ảnh là $Q = {{ show.q_on_basis }}$, nên

$$
A = {{ A | tex }} \qquad A\,Q = {{ show.q_on_columns }} = ({{ show.Aq | join(', ') }})
$$

Lỗi hay gặp ở đây là lấy luôn hai kết quả đề cho làm hai cột của $A$. Đó là nơi hai điểm của bạn rơi tới, không phải nơi $e_1$ và $e_2$ rơi tới.

Nếu checkpoint này khó hơn mức đáng lẽ, bài luyện tập dành cho nó là *Where the Basis Lands*.

## Tiếp theo

Bước thứ hai của quy trình. Nó được cho bằng lời, không phải bằng số.
