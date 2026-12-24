## Địa chỉ là nghiệm của một hệ phương trình

Từ bảng sang ảnh, bạn chỉ việc đi:

$$
{{ o | tex }} {{ k1.walk }} = {{ k1.pixel | tex }}
$$

Từ ảnh về bảng, bạn giải $Bc = q - o$. Đường từ gốc tới điểm ảnh của bạn là $q - o = ({{ k1.d | join(', ') }})$, và phần tử $x$, phần tử $y$ của nó mỗi cái cho một phương trình:

$$
{{ k1.eq_x }} \qquad {{ k1.eq_y }} \quad\Longrightarrow\quad c = {{ k1.c | tex }}
$$

![Đường đi tới $q$ trên lưới của bảng: trước tiên dọc theo $b_1$, rồi dọc theo $b_2$.{% if board == 'corner' %} Mũi tên ngắn là một phần của một bước.{% endif %}](figure:your_address)

## Sao không dùng tích vô hướng?

Ta dễ muốn đọc từng toạ độ một, bằng tích vô hướng (dot product) của $q - o$ với hai bước: ${{ k1.dots[0] }}$ và ${{ k1.dots[1] }}$. Đó không phải là $c$ của bạn. Chia thêm cho bình phương độ dài, như khi tính [hình chiếu (projection)](concept:vector-projection), cũng không ra:

$$
s_1 = \frac{b_1 \cdot (q - o)}{b_1 \cdot b_1} = {{ k1.s[0] }} \qquad s_2 = \frac{b_2 \cdot (q - o)}{b_2 \cdot b_2} = {{ k1.s[1] }}
$$

![Đường thẳng qua $o$ theo hướng $b_1$, có một chấm ở mỗi bước nguyên. Lưới trượt $q$ dọc theo $b_2$ tới đường thẳng này và đọc được $c_1$ (xanh lục). Hình chiếu hạ $q$ xuống theo góc vuông và đọc được $s_1$ (đỏ).](figure:slide_or_drop)

Lưới trượt $q$ tới đường thẳng **dọc theo $b_2$**. Hình chiếu hạ nó xuống **theo góc vuông**. Các con số cũng nói như vậy: thay ${q - o = c_1\,b_1 + c_2\,b_2}$ vào tích vô hướng với $b_1$.

$$
b_1 \cdot (q - o) = c_1\,(b_1 \cdot b_1) + c_2\,(b_1 \cdot b_2)
$$

Phần thứ hai làm hỏng lối tắt này: $b_1 \cdot b_2$ của bạn là ${{ k1.b12 }}$. Chỉ khi hai bước vuông góc với nhau thì phần đó mới bằng 0, và khi ấy $s_1$, $s_2$ chính là toạ độ. Trên mọi lưới khác, bạn phải giải hệ.

## Tiếp theo

Hai bước không nằm trên cùng một đường thẳng cho mỗi điểm ảnh đúng một địa chỉ. Nếu có người đưa thêm cho bạn bước thứ ba thì sao?
