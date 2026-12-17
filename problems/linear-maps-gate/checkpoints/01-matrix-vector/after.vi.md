## Kết quả cho thấy điều gì

$$
A = {{ A | tex }}
$$

Hãy nhìn hai điểm bạn được cho. Bạn có thể dựng $e_1 = (1, 0)$ và $e_2 = (0, 1)$ từ chúng:

$$
e_1 = {{ show.e1_on }} \qquad e_2 = {{ show.e2_on }}
$$

Một ánh xạ tuyến tính giữ nguyên những tổ hợp như vậy. Nên $e_1$ rơi vào đúng tổ hợp đó của hai ảnh, và $e_2$ cũng vậy:

$$
A e_1 = {{ show.e1_lands }} \qquad A e_2 = {{ show.e2_lands }}
$$

![Hình vuông đơn vị, và hình bình hành mà $A$ biến nó thành. Hai cạnh $Ae_1$ và $Ae_2$ của nó là các cột của $A$.](figure:columns_of_A)

Hai điểm rơi đứng cạnh nhau trong $A$, làm các cột của nó. Nếu viết chồng lên nhau, thành các hàng, thì cũng bốn con số đó tạo ra ma trận của một ánh xạ khác.

Góc của mảnh ảnh là $Q = {{ show.q_on_basis }}$, nên nó rơi vào đúng tổ hợp đó của các cột:

$$
A\,Q = {{ show.q_on_columns }} = ({{ show.Aq | join(', ') }})
$$

![Mảnh ảnh (nét đứt) sau bước thứ nhất (màu tím). Góc $Q$ của nó rơi vào $AQ$.](figure:patch_moves)

Nếu checkpoint này khó hơn mức đáng lẽ, bài luyện tập dành cho nó là *Where the Basis Lands*.

## Tiếp theo

Bước thứ hai của quy trình. Nó được cho bằng lời, không phải bằng số.
