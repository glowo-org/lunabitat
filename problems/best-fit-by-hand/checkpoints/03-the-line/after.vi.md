## Các phần dư bù trừ cho nhau

Đường thẳng của bạn là

$$
y = {{ line.formula }}
$$

![Bốn điểm của bạn và đường thẳng bình phương tối thiểu của chúng (xanh lá). Mỗi đoạn tím là một phần dư, kèm giá trị của nó. Điểm rỗng là trọng tâm của bốn điểm.](figure:fitted_line)

Tổng bình phương các phần dư (leftover) là ${{ line.sse_work }} = {{ line.sse }}$. Không điểm nào trong bốn điểm nằm trên đường thẳng tốt nhất, nhưng các phần dư của chúng bù trừ cho nhau. Hãy cộng chúng lại, rồi cộng lại lần nữa sau khi nhân mỗi phần dư với $x_i$ của nó:

$$
{{ line.left_sum }} = 0
$$

$$
{{ line.left_x }} = 0
$$

Đây chính là hai phương trình chuẩn (normal equations) của bạn: phần dư trực giao (orthogonal) với từng cột của $A$.

- **Trực giao với cột số 1:** các điểm lệch lên trên đường thẳng bao nhiêu thì cũng lệch xuống dưới bấy nhiêu. Chia phương trình này, $m \sum x_i + 4q = \sum y_i$, cho 4, bạn thấy đường thẳng đi qua **trọng tâm (centroid)** của các điểm, tức điểm có toạ độ là trung bình của các $x_i$ và trung bình của các $y_i$. Trọng tâm của bạn là $({{ line.centroid | join(', ') }})$.
- **Trực giao với cột $x$:** các phần dư không nghiêng về một phía. Nếu chúng âm ở bên trái và dương ở bên phải, một đường thẳng có hệ số góc lớn hơn sẽ khớp tốt hơn.

## Đường thẳng qua hai trong số các điểm

Đường thẳng qua điểm đầu và điểm cuối của bạn, $y = {{ line.two_formula }}$, khớp chính xác hai điểm đó và dồn toàn bộ sai số cho hai điểm còn lại. Tổng bình phương của nó là ${{ line.two_sse }}$, còn của bạn là ${{ line.sse }}$.

Bình phương tối thiểu (least squares) tính đến mọi điểm, kể cả điểm sai. Một điểm lệch xa gấp mười lần thì nặng gấp một trăm lần, nên chỉ một điểm cạnh dò nhầm vào bóng râm cũng kéo cả đường thẳng về phía nó. *Robust Line Fitting* quyết định trước xem nên tin những điểm nào.

## Tiếp theo

Thêm một ẩn là thêm một cột vào $A$. Checkpoint cuối cùng khớp một mặt phẳng.
