## "Nằm trên" nghĩa là "vuông góc với"

Đường thẳng $l$ đi qua hai điểm ảnh $p$ và $q$ thoả mãn $l \cdot p = 0$ và $l \cdot q = 0$. Vậy vectơ $l$ vuông góc với cả hai, và tích có hướng cho bạn đúng một vectơ như thế. Tương tự, điểm ảnh $x$ nằm trên hai đường thẳng $l$ và $m$ thì vuông góc với cả hai:

$$
l = p \times q \qquad \qquad x = l \times m
$$

{% if mode == "join_first" -%}
Với các số của bạn, $P$ và $Q$ cho đường thẳng ${{ eq_line }}$:

$$
p \times q = {{ P_h | tex }} \times {{ Q_h | tex }} = {{ line_raw | tex }}{% if line_small %} = {{ line_factor }} {{ line_small | tex }}{% endif %}
$$

Lấy tích có hướng của nó với $m$, bạn được điểm mà hai đường thẳng cắt nhau:

$$
l \times m = {{ line_raw | tex }} \times {{ line_m | tex }} = {{ meet_raw | tex }}
$$

Chia cho thành phần cuối, ${{ meet_raw[2] }}$, bạn đọc ra điểm ảnh ${{ meet_tex }}$.
{%- else -%}
Với các số của bạn, hai đường thẳng $m$ và $k$ cho điểm mà chúng cắt nhau:

$$
m \times k = {{ line_m | tex }} \times {{ line_k | tex }} = {{ meet_raw | tex }}
$$

Chia cho thành phần cuối, ${{ meet_raw[2] }}$, bạn đọc ra điểm ảnh $X = {{ meet_tex }}$. Lấy tích có hướng của chính vectơ đó, khi chưa chia, với $R$, bạn được đường thẳng ${{ eq_line }}$:

$$
{{ meet_raw | tex }} \times {{ R_h | tex }} = {{ line_raw | tex }}{% if line_small %} = {{ line_factor }} {{ line_small | tex }}{% endif %}
$$
{%- endif %}

![Vẫn các đường thẳng của bạn, thêm đường thẳng $l$ (xanh lục) và điểm ảnh {% if mode == "join_first" %}nơi $l$ cắt $m${% else %}$X$ nơi $m$ cắt $k${% endif %} (chấm xanh lục). Hình vuông xám là bức ảnh.](figure:your_answer)

Lỗi hay gặp là quên chia: khi thành phần cuối là ${{ meet_raw[2] }}$, hai thành phần đầu chưa phải là điểm ảnh. Còn thứ tự của hai thừa số ở đây không quan trọng. Đổi chỗ chúng chỉ làm kết quả nhân với $-1$, và đó vẫn là đường thẳng ấy hay điểm ảnh ấy.

## Khi thành phần cuối bằng 0

$$
m \times n = {{ far_raw | tex }}{% if far_factor != 1 %} = {{ far_factor }} {{ (direction + [0]) | tex }}{% endif %}
$$

Không chia được cho 0: $m$ và $n$ song song, và không có điểm ảnh nào nằm trên cả hai. Phần còn lại, $({{ direction | join(', ') }})$, là hướng của hai đường thẳng: đường thẳng $a x + b y + c = 0$ chạy dọc theo $(b, -a)$. Một vectơ như vậy gọi là **điểm ở vô cực (point at infinity)**.

![Hai đường thẳng $m$ và $n$ chạy song song. Hai mũi tên xanh lục chỉ dọc theo chúng, theo hướng $({{ direction | join(', ') }})$ mà $m \times n$ cho ra.](figure:parallel)

Trong một bức ảnh chụp dọc theo đường ray thẳng, hai thanh ray chụm dần vào nhau, và điểm ảnh nơi chúng sẽ gặp nhau gọi là **điểm tụ (vanishing point)**. Chọn hai điểm ảnh trên mỗi thanh ray, thì $(p_1 \times p_2) \times (p_3 \times p_4)$ chính là điểm đó. Nếu trong ảnh hai thanh ray vẫn song song, kết quả có thành phần cuối bằng 0 và cho biết hướng của chúng, nên code không cần xử lý riêng trường hợp nào.

Vậy là một phép toán đã trả lời mọi câu hỏi của bài này. Tích có hướng vuông góc với hai thừa số của nó, độ dài của nó là một diện tích, và hướng của nó phân biệt hai phía.
