## Ngọn đèn và bức ảnh của nó có cùng toạ độ

{% if light == 'forward' %}Đặt ba ngọn đèn của bạn làm các cột của một ma trận, thì toạ độ của $l$ là nghiệm của một hệ:

$$
{{ k3.L | tex }} \begin{bmatrix} c_1 \\ c_2 \\ c_3 \end{bmatrix} = {{ target | tex }} \quad\Longrightarrow\quad c = {{ k3.c | tex }}
$$

Bức ảnh dưới $l$ có cùng toạ độ đó trong cơ sở gồm ba bức ảnh. Điểm ảnh trên cùng bên trái là ${{ k3.first_pixel }} = {{ k3.photo[0][0] }}$, và cả bức ảnh là

$$
{{ k3.combo_photos }} = {{ k3.photo | tex }}
$$
{% else %}Mỗi điểm ảnh cho một phương trình. Ba điểm ảnh trên cùng bên trái, trên cùng bên phải và dưới cùng bên trái là đủ:

$$
\begin{aligned} {{ k3.eqs[0] }} \\ {{ k3.eqs[1] }} \\ {{ k3.eqs[2] }} \end{aligned} \quad\Longrightarrow\quad c = {{ k3.c | tex }}
$$

Điểm ảnh dưới cùng bên phải dùng để kiểm tra: ${{ k3.fourth }} = {{ shot[1][1] }}$, đúng như trong ảnh. Ngọn đèn có cùng toạ độ đó trong cơ sở gồm ba ngọn đèn:

$$
l = {{ k3.combo_lamps }} = {{ k3.lamp | tex }}
$$
{% endif %}
![Ba bức ảnh cùng với hệ số của chúng, và bức ảnh dưới ngọn đèn $l$.](figure:relit)

{% if light == 'forward' %}Chỗ dễ sai là lấy luôn các phần tử của $l$ làm hệ số. Chúng là toạ độ của $l$ trong cơ sở chính tắc (standard basis), còn ảnh của bạn không được chụp dưới các ngọn đèn nằm dọc theo ba trục. Tổ hợp ${{ k3.standard_combo }}$ không phải là bức ảnh cần tìm: nó có ${{ k3.standard[0] | join(', ') }}$ ở hàng trên và ${{ k3.standard[1] | join(', ') }}$ ở hàng dưới.{% else %}Chỗ dễ sai là nộp luôn $c$ làm ngọn đèn. Các phần tử $({{ k3.lamp | join(', ') }})$ của $l$ là toạ độ của nó trong cơ sở chính tắc (standard basis), còn $c$ là toạ độ của nó trong cơ sở gồm ba ngọn đèn của bạn.{% endif %}

## Ba bức ảnh là đủ

Một bức ảnh có bốn điểm ảnh là một vectơ có bốn phần tử, và các vectơ như vậy lấp đầy một không gian có số chiều (dimension) là 4. Nhưng mọi ngọn đèn đều là tổ hợp của ba ngọn đèn của bạn, nên mọi bức ảnh của vật đều là tổ hợp của ba bức ảnh của bạn. Các bức ảnh chụp được từ vật này chỉ chiếm một phần của không gian đó, một phần có số chiều là 3, và $P_1$, $P_2$, $P_3$ là một cơ sở của phần ấy.

Một bức ảnh thật có hàng triệu điểm ảnh, nhưng với một vật nhám không có bóng tối thì con số đó vẫn là 3. Vì thế việc chiếu sáng lại cần ba bức ảnh, chứ không cần hình dạng của vật.

Trên một tấm bảng hay giữa các bức ảnh, cơ sở là một bộ vectơ độc lập tới được mọi nơi, và toạ độ của một vectơ là cách đi duy nhất tới nó. Bài tiếp theo, *Same Map, Other Axes*, hỏi một ánh xạ (map) trông thế nào trong cơ sở của riêng bạn.
