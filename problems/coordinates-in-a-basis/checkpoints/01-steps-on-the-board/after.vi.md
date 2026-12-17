## Điểm ảnh của điểm trên bảng

Bắt đầu ở gốc. Toạ độ thứ nhất, ${{ at[0] }}$, đếm số bước dọc theo $b_1$, và toạ độ thứ hai, ${{ at[1] }}$, đếm số bước dọc theo $b_2$. Số âm là đi lùi.

$$
{{ o | tex }} {{ k1.walk }} = {{ k1.pixel | tex }}
$$

![Lưới của bảng của bạn, kéo dài ra khắp ảnh, và đường đi từ $o$ tới điểm $({{ at | join(', ') }})$ của bảng.{% if board == 'centre' %} Mũi tên ngắn là nửa bước.{% endif %}](figure:your_walk)

## Toạ độ của điểm ảnh

Đường từ gốc tới điểm ảnh là $q - o = ({{ k1.d | join(', ') }})$. Các phần tử $x$ và các phần tử $y$ của nó cho hai phương trình

$$
{{ k1.eq_x }} \qquad {{ k1.eq_y }}
$$

và nghiệm của chúng là

$$
c = {{ k1.c | tex }}
$$

![Đường đi tới $q$ trên lưới của bảng của bạn: trước tiên dọc theo $b_1$, rồi dọc theo $b_2$.{% if board == 'corner' %} Mũi tên ngắn là một phần của một bước.{% endif %}](figure:your_address)

{% if board == 'corner' %}Điểm ảnh của bạn nằm giữa các đỉnh của bảng, nên ít nhất một toạ độ của nó là phân số. Điều đó là bình thường: một điểm trên bảng không nhất thiết là một đỉnh. Một vết đánh dấu nằm bên trong một ô vuông, hay một điểm ảnh bạn bấm vào, có toạ độ phân số trên bảng.{% else %}Điểm ảnh của bạn là một đỉnh của bảng: cả hai toạ độ đều là số nguyên. Một bộ dò dùng đúng điều này để biết nó vừa tìm thấy đỉnh nào.{% endif %}

## Sao không dùng tích vô hướng?

Bạn biết một công cụ đo xem một vectơ vươn xa bao nhiêu theo một hướng: tích vô hướng (dot product), và cùng với nó là hình chiếu (projection) của *Along the Line and Away from It*. Thật dễ muốn dùng nó để đọc toạ độ, từng cái một:

$$
s_1 = \frac{b_1 \cdot (q - o)}{b_1 \cdot b_1} \qquad s_2 = \frac{b_2 \cdot (q - o)}{b_2 \cdot b_2}
$$

Với các số của bạn, cách đó cho $s = ({{ k1.s | join(', ') }})$, còn toạ độ là $c = ({{ k1.c | join(', ') }})$. Không có phép chia thì còn lệch xa hơn: hai tích vô hướng là ${{ k1.dots[0] }}$ và ${{ k1.dots[1] }}$.

![Đường thẳng của $b_1$ đi qua $o$, có một chấm ở mỗi bước nguyên. Lưới đọc $c_1$ bằng cách trượt $q$ theo hướng của $b_2$ cho tới khi gặp đường thẳng đó (xanh lục). Hình chiếu hạ $q$ xuống đường thẳng theo góc vuông (đỏ), và rơi vào $s_1$.](figure:slide_or_drop)

Hãy nhìn hai đường nét đứt. Lưới của bảng đọc $c_1$ bằng cách trượt **dọc theo $b_2$**. Hình chiếu đi tới đường thẳng theo đường ngắn nhất, **theo góc vuông**. Hai cách gặp đường thẳng ở cùng một chỗ chỉ khi chính $b_2$ vuông góc với $b_1$.

Các con số cũng nói điều đó. Thay đường đi $q - o = c_1\,b_1 + c_2\,b_2$ vào tích vô hướng với $b_1$:

$$
b_1 \cdot (q - o) = c_1\,(b_1 \cdot b_1) + c_2\,(b_1 \cdot b_2)
$$

Với các số của bạn, dòng này là ${{ k1.dots[0] }} = {{ k1.split }}$. Phần thứ nhất là phần bạn muốn. Phần thứ hai có mặt vì $b_2$ của bạn cũng hướng một chút theo $b_1$: $b_1 \cdot b_2 = {{ k1.b12 }}$, khác 0.

Vậy hãy tách bạch hai trường hợp này.

- Các vectơ của cơ sở vuông góc với nhau: khi đó công thức hình chiếu cho ra toạ độ, từng cái một. Nếu các vectơ còn có độ dài 1 thì chỉ riêng tích vô hướng đã cho ra toạ độ. Cơ sở chính tắc là như vậy, và đó là lý do $x$ và $y$ dễ đọc đến thế. Một cơ sở như vậy được gọi là **trực chuẩn (orthonormal)**, và các bài sau của khối này nói về chúng.
- Mọi cơ sở khác: giải $Bc = q - o$.

## Thử xem

Dưới đây lại là bảng của bạn, với gốc của nó ở tâm hình và $y$ hướng xuống. Mũi tên xanh lam là $b_1$ và mũi tên cam là $b_2$; ma trận dưới hình là $B$. {% if k1.carried == 'q' %}Điểm xanh lục là điểm ảnh $q$ của bạn, có toạ độ trên bảng là $({{ k1.c | join(', ') }})$.{% else %}Điểm xanh lục $a$ có toạ độ trên bảng là $({{ k1.carried_c | join(', ') }})$. ($q$ của bạn nằm quá xa so với khung nhìn này, nhưng nó cũng cư xử như vậy.){% endif %}

Hãy kéo đầu các mũi tên. Đây là điều một máy ảnh đang di chuyển gây ra cho cái bảng trong ảnh. Lưới thay đổi và điểm di chuyển theo, nhưng toạ độ trên bảng của nó vẫn giữ nguyên.

![Bảng của bạn với gốc ở tâm. Đặt đầu mũi tên xanh lam lên $(1, 0)$ và đầu mũi tên cam lên $(0, 1)$: giờ một bước của bảng là một điểm ảnh, và toạ độ trên bảng trùng với $x$ và $y$. Sau đó đặt đầu mũi tên cam lên đường thẳng của mũi tên xanh lam: lưới sập xuống đường thẳng đó, và hai mũi tên không còn là một cơ sở nữa.](figure:drag_the_board)

## Tiếp theo

Hai bước không nằm trên cùng một đường thẳng cho mỗi điểm ảnh đúng một địa chỉ. Điều gì xảy ra khi có người đưa cho bạn bước thứ ba?
