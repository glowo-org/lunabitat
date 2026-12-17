## Ba tích có hướng đã cho biết gì

{% if mode == "join_first" -%}
**Nối.** $p \times q = {{ line_raw | tex }}$ là đường thẳng ${{ eq_line }}$ đi qua $P$ và $Q$.{% if line_small %} Các thành phần của nó có ước chung, và ${{ line_small | tex }}$ là cùng đường thẳng đó.{% endif %}

**Cắt.** Với $l$ giữ nguyên như tích đó cho ra, $l \times m = {{ meet_raw | tex }}$. Chia cho thành phần cuối, ${{ meet_raw[2] }}$, bạn được điểm ảnh ${{ meet_tex }}$.
{%- else -%}
**Cắt.** $m \times k = {{ meet_raw | tex }}$. Chia cho thành phần cuối, ${{ meet_raw[2] }}$, bạn được điểm ảnh $X = {{ meet_tex }}$.

**Nối.** Lấy tích đó mà không chia, rồi nhân có hướng với $R$ viết thành $({{ R | join(', ') }}, 1)$. Bạn được ${{ line_raw | tex }}$: đường thẳng ${{ eq_line }}$ đi qua $X$ và $R$.{% if line_small %} Các thành phần của nó có ước chung, và ${{ line_small | tex }}$ là cùng đường thẳng đó.{% endif %}
{%- endif %}

![Lại các đường thẳng của bạn, cùng đường thẳng $l$ (xanh lục) và điểm ảnh {% if mode == "join_first" %}nơi $l$ cắt $m${% else %}$X$ nơi $m$ cắt $k${% endif %} (chấm xanh lục). Hình vuông xám là bức ảnh.](figure:your_answer)

**Song song.** $m \times n = {{ far_raw | tex }}${% if far_factor != 1 %}, tức ${{ far_factor }}$ lần ${{ (direction + [0]) | tex }}${% endif %}.

Ba nhận xét.

- **Thứ tự không quan trọng.** $b \times a$ bằng $-(a \times b)$, mà một đường thẳng nhân $-1$ vẫn là đường thẳng đó, một điểm nhân $-1$ vẫn là điểm đó. Ở checkpoint 1 và 2, dấu chính là đáp số. Ở đây tỉ lệ là tuỳ ý, và dấu là một phần của tỉ lệ.
- **Chia sau cùng, và chỉ để đọc điểm ảnh.** Trong lúc tính, mọi bội của một vectơ thuần nhất đều tốt như nhau. Bạn thấy điểm ảnh khi thành phần cuối bằng 1. Hai thành phần đầu của một vectơ kết thúc bằng ${{ meet_raw[2] }}$ không phải là điểm ảnh.
- **Thành phần cuối bằng 0 không phải là lỗi.** $m$ và $n$ song song, nên không điểm ảnh nào nằm trên cả hai, và tích có hướng nói đúng như vậy: không có gì để chia. Phần còn lại, $({{ direction | join(', ') }})$, là phương của hai đường thẳng. Một đường thẳng $a x + b y + c = 0$ chạy dọc theo $(b, -a)$, vuông góc với $(a, b)$; $c$ chỉ dịch nó sang ngang. Đi mãi dọc theo một trong hai đường thẳng, đây là hướng bạn đang tiến tới. Một vectơ như vậy gọi là **điểm ở vô cực** (point at infinity). Khi tính cả những điểm này, hai đường thẳng khác nhau luôn cắt nhau tại đúng một điểm, nên code tìm giao điểm bằng tích có hướng không cần trường hợp riêng cho đường song song.

![Hai đường thẳng $m$ và $n$ chạy song song. Các mũi tên xanh lục chỉ dọc theo cả hai, theo phương $({{ direction | join(', ') }})$ mà $m \times n$ cho ra.](figure:parallel)

<!-- page -->

## Nơi hai đường thẳng của một bức ảnh gặp nhau

Hai thanh ray của một đường tàu thẳng không bao giờ gặp nhau. Trong một bức ảnh chụp dọc theo đường tàu, chúng lại gặp nhau: ảnh của chúng là hai đường thẳng chụm vào nhau, và điểm ảnh nơi hai đường đó cắt nhau là **điểm tụ** (vanishing point) của đường tàu.

![Một đường tàu nhìn dọc theo chiều dài. Hai điểm ảnh được nhấp trên mỗi thanh ray cho hai đường thẳng (nét đứt), và chúng gặp nhau tại điểm tụ $v$, trên đường chân trời.](figure:rails)

Để tìm nó, bạn làm đúng điều vừa làm. Nhấp hai điểm ảnh trên mỗi thanh ray, $p_1, p_2$ và $p_3, p_4$. Khi đó

$$
v = (p_1 \times p_2) \times (p_3 \times p_4)
$$

là điểm tụ: hai phép nối và một phép cắt, ba tích có hướng, không có trường hợp đặc biệt nào. Nếu camera nhìn đường tàu thẳng từ bên hông, hai thanh ray vẫn song song trong ảnh, và $v$ ra với thành phần cuối bằng 0, giống như $m \times n$ của bạn. Không có gì hỏng cả. Điểm tụ đã đi ra vô cực, và hai thành phần đầu của nó vẫn cho phương của các thanh ray trong ảnh.

Đây là điều camera làm với các đường thẳng song song: nó lấy phương chung của chúng, một điểm ở vô cực của thế giới, và đặt nó vào một điểm ảnh. Từ đó suy ra được nhiều điều.

- **Đường chân trời** (horizon). Mọi đường thẳng nằm trên mặt đất và cùng hướng đều chung một điểm tụ. Một hướng khác trên mặt đất cho một điểm tụ khác. Đường thẳng đi qua hai điểm tụ như vậy, thêm một tích có hướng nữa, là đường chân trời của mặt đất.
- **Hiệu chỉnh camera** (calibration). Điểm tụ của ba hướng vuông góc với nhau từng đôi một, chẳng hạn các cạnh của một toà nhà, đủ để tìm tiêu cự của camera đã chụp bức ảnh, nếu điểm ảnh của nó vuông.
- **Đường thẳng là dữ liệu.** Ma trận cơ bản (fundamental matrix) của hai góc nhìn biến một điểm ảnh của góc nhìn này thành một đường thẳng của góc nhìn kia, cho dưới dạng ba con số $(a, b, c)$. Giờ bạn biết cách đọc chúng, cách kiểm tra một điểm ảnh có nằm trên đường thẳng đó không, và cách nhân có hướng nó với một đường thẳng khác.

Các cạnh thật được tìm ra kèm nhiễu. Ba đường thẳng lẽ ra phải đi qua một điểm tụ lại lệch nhau một chút, và không một tích có hướng nào chọn được một điểm. Câu hỏi trở thành: $x$ nào làm cho mọi $l_i \cdot x$ cùng nhỏ nhất có thể? Đó là một bài toán bình phương tối thiểu (least squares), dành cho một khối sau.

## Một phép toán

- $a \times b$ **vuông góc** với $a$ và $b$: vectơ pháp tuyến của một tam giác, đường thẳng đi qua hai điểm ảnh, điểm nằm trên hai đường thẳng.
- **Độ dài** của nó là một diện tích: gấp đôi diện tích tam giác.
- **Dấu** của nó là một phía: bạn thấy mặt nào của một tam giác, và một điểm ảnh nằm bên trái hay bên phải một cạnh.
