## Một địa chỉ trên tấm đánh dấu

{% if given == "corners" -%}
Đỉnh $p_0$ là gốc toạ độ của tấm đánh dấu (marker), và từ đây được gọi là $o$. Hai cạnh dẫn từ đó tới hai đỉnh kia:

$$
e_1 = p_1 - p_0 = {{ e1 | tex }} \qquad e_2 = p_2 - p_0 = {{ e2 | tex }}
$$

{% endif -%}
![Lưới mà hai cạnh của bạn kẻ ra trên ảnh, với tấm đánh dấu tô xám. Đường đi dẫn từ $o$ tới $q$: trước hết dọc theo $e_1$, rồi dọc theo $e_2$. Vòng tròn xanh lục là điểm $\left({{ k1.at | join(", ") }}\right)$.](figure:on_the_marker)

Hai cạnh không nằm trên cùng một đường thẳng, nên chúng là một **cơ sở** (basis) của ảnh: từ $o$ tới mỗi điểm ảnh có đúng một đường đi dọc theo chúng. Với $q$, đường đi đó phải đi hết đoạn $q - o = ({{ k1.d | join(", ") }})$:

$$
c_1\,e_1 + c_2\,e_2 = {{ k1.d | tex }} \qquad c = {{ k1.c | tex }}
$$

Chiều ngược lại dễ hơn. Bạn đã biết đường đi, và chỉ cần đi theo nó là tới điểm ảnh:

$$
{{ o | tex }} {{ k1.walk }} = {{ k1.pixel | tex }}
$$

Lỗi hay gặp ở đây là tìm $c$ bằng tích vô hướng (dot product). Lấy tích vô hướng của $q - o$ với từng cạnh, rồi chia cho bình phương độ dài của cạnh đó, bạn được $\left({{ k1.s | join(", ") }}\right)$, và đó không phải là $c$. Cách này chỉ đúng khi hai cạnh vuông góc với nhau. Trong ảnh, hai cạnh của bạn bị nghiêng: ${e_1 \cdot e_2} = {{ k1.e12 }}$, khác 0.

Nếu checkpoint này khó hơn mức đáng lẽ, bài luyện tập dành cho nó là *A Grid of Your Own*.

## Tiếp theo

Vẫn hai cạnh đó, lần này là cơ sở để mô tả một ánh xạ.
