---
title: Một phép quay
label_R: "Ma trận $R$ của phép quay quanh gốc toạ độ một góc ${{ turn.deg }}^\circ$, {{ words.turn_sense }} khi bạn nhìn vào {{ words.turn_medium }}, trong hệ toạ độ có $x$ hướng sang phải và $y$ {{ words.turn_y }}: điền từng phần tử như khi bạn viết tay"
label_k: "Vị trí của điểm $({{ turn.point | join(', ') }})$ sau phép quay: toạ độ $x$ ở ô trên, toạ độ $y$ ở ô dưới"
---
Ánh xạ đầu tiên là một **phép quay** (rotation) quanh gốc toạ độ. Nơi $e_1 = (1, 0)$ rơi tới là cột thứ nhất của ma trận, và nơi $e_2 = (0, 1)$ rơi tới là cột thứ hai.

Phép quay không đổi độ dài, nên cả hai đều rơi trên [đường tròn đơn vị (unit circle)](concept:unit-circle). Trên đường tròn đó, điểm ở góc $\alpha$, đo từ chiều dương trục $x$ **về phía chiều dương trục $y$**, là $(\cos\alpha, \sin\alpha)$.

## Ví dụ

Trên giấy kẻ ô, với $y$ hướng lên, phép quay một phần tư vòng ngược chiều kim đồng hồ đưa $e_1$ tới $(0, 1)$ và $e_2$ tới $(-1, 0)$. Đặt hai điểm rơi cạnh nhau, ta có ma trận của nó:

$$
\begin{bmatrix} 0 & -1 \\ 1 & 0 \end{bmatrix}
$$

![Phép quay một phần tư vòng: $e_1$ rơi vào $(0, 1)$ và $e_2$ rơi vào $(-1, 0)$. Các mũi tên mờ cho thấy chỗ cũ của chúng.](figure:example_quarter)

## Phép quay của bạn

{% if turn.frame == "paper" -%}
Một tờ giấy kẻ ô, với $x$ hướng sang phải và $y$ hướng **lên**.

Tờ giấy quay quanh gốc toạ độ một góc ${{ turn.deg }}^\circ$, **{{ words.turn_sense }}** khi bạn nhìn vào nó.
{%- else -%}
Một bức ảnh trên màn hình, với $x$ hướng sang phải và $y$ hướng **xuống**, đúng như toạ độ điểm ảnh (pixel). Gốc toạ độ đã được đặt ở tâm bức ảnh.

Một quy trình huấn luyện quay bức ảnh quanh tâm của nó một góc ${{ turn.deg }}^\circ$, **{{ words.turn_sense }}** khi bạn nhìn vào màn hình.
{%- endif %}

![{% if turn.frame == "paper" %}Tờ giấy{% else %}Màn hình{% endif %} của bạn, với $y$ {{ words.turn_y }}. Bên trái: $e_1$, $e_2$ và đường tròn đơn vị; mũi tên xám chỉ cho biết quay theo chiều nào, không cho biết quay bao xa. Bên phải: điểm $K$.](figure:your_turn)

## Nhiệm vụ

1. Viết ma trận $R$ của phép quay này: ma trận mà $Rx$ là vị trí của điểm $x$ sau phép quay, với mọi $x$.
2. {% if turn.frame == "paper" %}Một điểm được đánh dấu trên tờ giấy{% else %}Một điểm mốc (keypoint) được gán nhãn trong bức ảnh{% endif %} tại $K = ({{ turn.point | join(", ") }})$. Sau phép quay, nó ở đâu?

## Cần nộp

- $R$, từng phần tử như khi bạn viết tay: biểu mẫu có hai hàng, mỗi hàng hai ô.
- Vị trí của $K$ sau phép quay: toạ độ $x$ ở ô trên, toạ độ $y$ ở ô dưới.

Mọi phần tử đều có dạng chính xác, có $\sqrt{3}$ ở những chỗ cần.

## Ghi chú

Chỉ cần một hình phác là tính xong: đường tròn, và hai mũi tên trước và sau khi quay. Hãy vẽ các trục đúng như trang này vẽ, và quay các mũi tên theo chiều của mũi tên xám.
