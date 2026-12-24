## Một mũi tên đứng yên, một mũi tên trượt

![Phép trượt của bạn trên hình vuông đơn vị (nét đứt): $Se_1$ và $Se_2$ là nơi $e_1$ và $e_2$ rơi tới. Mũi tên xám là đoạn trượt $k$.](figure:basis_slides)

{% if slant.axis == "x" -%}
$e_1$ nằm trên trục $x$, trục mà phép trượt để yên, nên nó vẫn ở $(1, 0)$. $e_2 = (0, 1)$ có $y = 1$, nên nó trượt đi một đoạn $k$ và rơi vào $(k, 1)$. Mọi phép trượt dọc trục $x$ đều có ma trận

$$
\begin{bmatrix} 1 & k \\ 0 & 1 \end{bmatrix}
$$

Đầu mút của nét chữ, $T = ({{ slant.tip | join(", ") }})$, trượt đi một đoạn bằng $k$ nhân với $y$ của nó. Để tới được trục $y$, nó phải trượt đi ${{ slant.show.need }}$:
{%- else -%}
$e_2$ nằm trên trục $y$, trục mà phép trượt để yên, nên nó vẫn ở $(0, 1)$. $e_1 = (1, 0)$ có $x = 1$, nên nó trượt đi một đoạn $k$ và rơi vào $(1, k)$. Mọi phép trượt dọc trục $y$ đều có ma trận

$$
\begin{bmatrix} 1 & 0 \\ k & 1 \end{bmatrix}
$$

Đầu mút của đường chân chữ, $T = ({{ slant.tip | join(", ") }})$, trượt đi một đoạn bằng $k$ nhân với $x$ của nó. Để tới được trục $x$, nó phải trượt đi ${{ slant.show.need }}$:
{%- endif %}

$$
k \cdot {{ slant.show.across }} = {{ slant.show.need }} \qquad k = {{ slant.show.k }}
$$

Với $Q = {{ slant.show.on_basis }}$, ta được

$$
S = {{ slant.show.S | tex }} \qquad S\,Q = {{ slant.show.image | tex }}
$$

![Bên trái: chữ viết và $Q$ trước phép trượt. Bên phải: sau phép trượt, {% if slant.axis == "x" %}các nét đứng thẳng{% else %}đường chân chữ nằm ngang{% endif %}, và $Q$ đã tới $SQ$.](figure:deskew)

{% if slant.axis == "x" -%}
Một phép quay cũng dựng được nét chữ đứng thẳng, nhưng nó làm nghiêng đường chân chữ (baseline). Phép trượt dọc trục $x$ không đổi toạ độ $y$ nào, nên đường chân chữ vẫn nằm ngang và mọi chữ cái giữ nguyên chiều cao. Đó là lý do người ta dùng phép trượt để nắn chữ viết nghiêng trước khi cho chương trình đọc.
{%- else -%}
Một phép quay cũng đưa được đường chân chữ về nằm ngang, nhưng nó làm nghiêng các nét dọc. Phép trượt dọc trục $y$ không đổi toạ độ $x$ nào, nên các nét dọc vẫn đứng thẳng và mọi chữ cái giữ nguyên vị trí dọc theo dòng. Đó là lý do người ta dùng phép trượt để nắn chữ viết như vậy trước khi cho chương trình đọc.
{%- endif %}

## Hệ số đặt nhầm ô

Lỗi hay gặp là đặt $k$ vào ô kia, ở phía bên kia đường chéo:

$$
{{ slant.show.transposed | tex }}
$$

Đây là một phép trượt dọc trục ${{ slant.other_axis }}$. Các cột của nó cho thấy điều đó: nó để $e_{{ 2 if slant.axis == "x" else 1 }}$ đứng yên và di chuyển $e_{{ 1 if slant.axis == "x" else 2 }}$. Bạn không cần học thuộc hệ số nằm ở ô nào: hãy hỏi vectơ cơ sở nào di chuyển, rồi viết điểm rơi của nó vào cột của nó.

Với phép quay, phép đối xứng và phép co giãn cũng vậy: $e_1$ đi đâu, và $e_2$ đi đâu? Đặt hai câu trả lời cạnh nhau, bạn có ma trận.
