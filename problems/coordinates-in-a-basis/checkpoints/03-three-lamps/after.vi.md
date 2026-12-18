## Các toạ độ

{% if light == 'forward' %}Các ngọn đèn là các cột của $L$, và hệ là

$$
{{ k3.L | tex }} \begin{bmatrix} c_1 \\ c_2 \\ c_3 \end{bmatrix} = {{ target | tex }}
$$

Phép khử cho

$$
c = {{ k3.c | tex }}
$$

Kiểm tra bằng cách đi theo nó:

$$
{{ k3.combo_lamps }} = {{ k3.lamp | tex }}
$$
{% else %}Điểm ảnh trên cùng bên trái, điểm ảnh trên cùng bên phải và điểm ảnh dưới cùng bên trái cho ba phương trình

$$
\begin{aligned} {{ k3.eqs[0] }} \\ {{ k3.eqs[1] }} \\ {{ k3.eqs[2] }} \end{aligned}
$$

Phép khử cho

$$
c = {{ k3.c | tex }}
$$

Điểm ảnh dưới cùng bên phải là phép kiểm tra: ${{ k3.fourth }} = {{ shot[1][1] }}$, đúng như phải thế.
{% endif %}
## {{ 'Bức ảnh' if light == 'forward' else 'Ngọn đèn' }}

{% if light == 'forward' %}Bức ảnh dưới $l$ là cùng tổ hợp đó của ba bức ảnh, theo từng điểm ảnh. Điểm ảnh trên cùng bên trái là ${{ k3.first_pixel }} = {{ k3.photo[0][0] }}$, và cả bức ảnh là

$$
{{ k3.combo_photos }} = {{ k3.photo | tex }}
$$
{% else %}Ngọn đèn là cùng tổ hợp đó của ba ngọn đèn:

$$
l = {{ k3.combo_lamps }} = {{ k3.lamp | tex }}
$$

![Ba ngọn đèn của bạn, và ngọn đèn $l$ đã cho ra bức ảnh thứ tư.](figure:found_lamp)

Các bức ảnh cho thấy cùng tổ hợp đó:
{% endif %}
![Ba bức ảnh cùng với hệ số của chúng, và bức ảnh dưới ngọn đèn $l$.](figure:relit)

Hãy nhìn dấu của các toạ độ của bạn. Không ngọn đèn nào có cường độ âm, nên không ai có thể dựng được ánh sáng này bằng cách vặn ba ngọn đèn của bạn to lên hay nhỏ xuống. Với các bức ảnh thì chẳng có gì khó: bạn trừ đi.

## Thứ bạn không hề cần đến

Mỗi điểm ảnh có vectơ $m$ của nó, thứ bạn không được thấy. Đây là các vectơ của bạn, theo thứ tự trên trái, trên phải, dưới trái, dưới phải:

$$
{{ k3.scene }}
$$

Kiểm tra một điểm ảnh: với điểm trên cùng bên trái, $m \cdot l = {{ k3.check }}$. Đó là điểm ảnh trên cùng bên trái của bức ảnh dưới $l$.

Bạn không có các vectơ này, và bạn cũng không cần chúng. Ba bức ảnh đã chứa mọi thứ máy ảnh có thể thấy ở vật này: ảnh của nó dưới bất kỳ ngọn đèn nào cũng là một tổ hợp của chúng. Điều đó nghĩa là thế này, tính bằng con số. Một bức ảnh có bốn điểm ảnh là một vectơ có bốn phần tử, và các vectơ như vậy lấp đầy một không gian có số chiều 4. Các bức ảnh của vật của bạn chỉ lấp đầy một phần của nó, một phần có số chiều 3: ba bức ảnh là một cơ sở của phần đó, và $c$ là toạ độ trong cơ sở ấy. Một bức ảnh thật có hàng triệu điểm ảnh, và với một vật nhám không có bóng đổ thì con số đó vẫn là 3.

Đây là cùng sự thật đó, nhìn từ phía bên kia. Với mỗi điểm ảnh, ba bức ảnh của bạn cho ba con số, và đó là $m \cdot l_1$, $m \cdot l_2$ và $m \cdot l_3$. Đó là một hệ ba phương trình cho $m$. Giải nó cho mọi điểm ảnh thì được độ nghiêng của từng mảnh, và từ các độ nghiêng là hình dạng của vật. Phương pháp này gọi là *photometric stereo*.

## Hai lối tắt không dùng được

- **Tích vô hướng.** Các số ${{ k3.dot_names }}$ là $({{ k3.dots | join(', ') }})$, không phải $c$ của bạn. Các {{ 'ngọn đèn' if light == 'forward' else 'bức ảnh' }} của bạn không vuông góc với nhau. Đây vẫn là cái bẫy như ở trên bảng.
- **Lấy các phần tử của ngọn đèn làm hệ số.** {% if light == 'forward' %}Với các phần tử của $l$ làm hệ số, bạn được ${{ k3.standard_combo }}$. Các điểm ảnh của nó là ${{ k3.standard[0] | join(', ') }}$ ở hàng trên và ${{ k3.standard[1] | join(', ') }}$ ở hàng dưới: một bức ảnh khác.{% else %}$c$ của bạn không phải là ngọn đèn: ngọn đèn là $({{ k3.lamp | join(', ') }})$.{% endif %} Các phần tử $x$, $y$, $z$ của một ngọn đèn là toạ độ của nó trong cơ sở chính tắc $e_1$, $e_2$, $e_3$. Chúng sẽ là hệ số đúng nếu ba bức ảnh được chụp với các ngọn đèn nằm dọc theo ba trục. Ảnh của bạn được chụp với $l_1$, $l_2$ và $l_3$, nên hệ số là toạ độ trong cơ sở đó.

## Luyện gì tiếp theo

Bạn đã dùng ba từ của bài này trong mặt phẳng, trong không gian, và giữa các bức ảnh: một **cơ sở (basis)** là một bộ vectơ độc lập tới được mọi nơi, **toạ độ (coordinates)** của một vectơ là các con số trong cách đi duy nhất của nó, và **số chiều (dimension)** là số vectơ mà một cơ sở cần.

Một vectơ có toạ độ khác nhau trong mỗi cơ sở. Bài tiếp theo của khối này, *Same Map, Other Axes*, đổi từ cơ sở này sang cơ sở khác bằng một ma trận, và hỏi một phép biến đổi trông thế nào trong một cơ sở của riêng bạn. Sau nó, khối này đi tiếp tới những cơ sở mà trong đó tích vô hướng đúng là cho ra toạ độ.

Nếu phép khử trong checkpoint này còn chậm, *Three Matches, One Affine Map* luyện nó. Nếu đường thẳng các cách đi ở checkpoint 2 còn mới với bạn, hãy quay lại *None, One or a Line of Them*.
