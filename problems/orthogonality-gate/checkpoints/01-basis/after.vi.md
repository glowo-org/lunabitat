## Kết quả cho thấy gì

{% if given == "corners" -%}
Hai cạnh là đường đi từ $p_0$ tới hai đỉnh kia:

$$
e_1 = p_1 - p_0 = {{ e1 | tex }} \qquad e_2 = p_2 - p_0 = {{ e2 | tex }}
$$

Đỉnh $p_0$ là gốc (origin) của tấm đánh dấu. Các hình vẽ gọi nó là $o$.

{% endif -%}
Hai cạnh không nằm trên cùng một đường thẳng. Vậy chúng là một **cơ sở (basis)** của ảnh: bắt đầu ở $o$, có đúng một đường đi dọc theo hai cạnh dẫn tới mỗi điểm ảnh.

![Lưới mà hai cạnh của bạn vẽ ra khắp ảnh, với tấm đánh dấu được tô xám. Đường đi dẫn từ $o$ tới $q$: trước tiên dọc theo $e_1$, rồi dọc theo $e_2$. Mũi tên ngắn là một phần của một cạnh. Vòng tròn xanh lục là dấu chữ thập. Lưới và đường đi có thể ra ngoài ảnh.](figure:on_the_marker)

**Giọt mực.** Đường từ đỉnh tới nó là $q - o = ({{ k1.d | join(", ") }})$. Toạ độ của nó là hai số sao cho $c_1\,e_1 + c_2\,e_2 = q - o$. Các phần tử $x$ cho một phương trình, và các phần tử $y$ cho một phương trình nữa:

$$
{{ k1.eq_x }} \qquad {{ k1.eq_y }}
$$

$$
c = {{ k1.c | tex }}
$$

**Dấu chữ thập.** Đây là chiều dễ, chỉ việc đi xuôi từ đỉnh:

$$
{{ o | tex }} {{ k1.walk }} = {{ k1.pixel | tex }}
$$

## Không phải tích vô hướng

Tích vô hướng (dot product) của $q - o$ với hai cạnh là ${{ k1.dots[0] }}$ và ${{ k1.dots[1] }}$. Chia mỗi số cho bình phương độ dài của cạnh tương ứng, bạn được $\left({{ k1.s | join(", ") }}\right)$. Đó cũng không phải là $c$.

Lối tắt này chỉ đúng khi hai vectơ của cơ sở vuông góc với nhau. Hai vectơ của bạn thì không: $e_1 \cdot e_2 = {{ k1.e12 }}$. Tấm đánh dấu là hình vuông trên tờ giấy của nó, nhưng một máy ảnh nhìn nó từ phía bên thì thấy một hình bình hành nghiêng. Trong ảnh, cách duy nhất để có toạ độ là giải một hệ hai phương trình.

Nếu checkpoint này khó hơn mức đáng lẽ, bài luyện tập dành cho nó là *A Grid of Your Own*.

## Tiếp theo

Vẫn hai cạnh đó, nhưng bây giờ chúng là cơ sở mà trong đó một ánh xạ được cho.
