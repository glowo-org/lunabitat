---
title: Một phép quay
label_R: "Ma trận $R$ của phép quay quanh gốc toạ độ một góc ${{ turn.deg }}^\circ$, {{ words.turn_sense }} khi bạn nhìn vào {{ words.turn_medium }}, trong hệ toạ độ có $x$ hướng sang phải và $y$ {{ words.turn_y }}: điền từng phần tử như khi bạn viết tay"
label_k: "Vị trí của điểm $({{ turn.point | join(', ') }})$ sau phép quay: toạ độ $x$ ở ô trên, toạ độ $y$ ở ô dưới"
---
*Where the Basis Lands* khép lại bằng một lời hứa: một phép quay, một phép đối xứng và một phép làm nghiêng đều có một ma trận hai hàng hai cột, và bạn tìm được nó mà không cần nhớ công thức nào. Bạn chỉ hỏi một câu hai lần.

- $e_1 = (1, 0)$ đi đâu? Đó là cột thứ nhất.
- $e_2 = (0, 1)$ đi đâu? Đó là cột thứ hai.

Trong checkpoint này, bạn hỏi câu đó cho một **phép quay** (rotation) quanh gốc toạ độ.

## Đường tròn đơn vị

Cả hai vectơ cơ sở đều dài 1, và phép quay quanh gốc toạ độ không đổi độ dài. Nên sau khi quay, $e_1$ và $e_2$ vẫn nằm trên đường tròn bán kính 1 quanh gốc. Bạn chỉ cần tìm xem mỗi vectơ đã đi bao xa quanh đường tròn.

Trên đường tròn đó, đo góc từ chiều dương trục $x$ **về phía chiều dương trục $y$**. Điểm ở góc $\alpha$ là

$$
(\cos\alpha,\ \sin\alpha)
$$

![Trên giấy kẻ ô, $y$ hướng lên: điểm ở góc $\alpha$ có $x$ là $\cos\alpha$ và $y$ là $\sin\alpha$.](figure:circle_angle)

Vậy $e_1$ ở góc $0^\circ$ và $e_2$ ở góc $90^\circ$. Trên giấy kẻ ô, với $y$ hướng lên, các góc đếm theo cách này tăng dần ngược chiều kim đồng hồ, như trong mọi sách giáo khoa toán.

Các giá trị bạn cần:

$$
\cos 30^\circ = \sin 60^\circ = \tfrac{\sqrt{3}}{2} \qquad \sin 30^\circ = \cos 60^\circ = \tfrac{1}{2}
$$

Với các góc nằm ngoài góc phần tư thứ nhất của đường tròn, các giá trị vẫn như vậy, chỉ khác dấu. Một hình phác đường tròn cho bạn biết dấu nào.

## Ví dụ

Trên giấy kẻ ô, với $y$ hướng lên, quay tờ giấy một phần tư vòng, tức $90^\circ$ ngược chiều kim đồng hồ. $e_1$ đang chỉ sang phải thì giờ chỉ lên trên: nó rơi vào $(0, 1)$. $e_2$ đang chỉ lên trên thì giờ chỉ sang trái: nó rơi vào $(-1, 0)$.

![Phép quay một phần tư vòng: $e_1$ rơi vào $(0, 1)$ và $e_2$ rơi vào $(-1, 0)$. Các mũi tên mờ cho thấy chỗ cũ của chúng.](figure:example_quarter)

Đặt hai điểm rơi cạnh nhau, bạn có ma trận của phép quay một phần tư vòng:

$$
\begin{bmatrix} 0 & -1 \\ 1 & 0 \end{bmatrix}
$$

## Đến lượt bạn

{% if turn.frame == "paper" -%}
Một tờ giấy kẻ ô, với $x$ hướng sang phải và $y$ hướng **lên**.

Tờ giấy quay quanh gốc toạ độ một góc ${{ turn.deg }}^\circ$, **{{ words.turn_sense }}** khi bạn nhìn vào nó.
{%- else -%}
Một bức ảnh trên màn hình, với $x$ hướng sang phải và $y$ hướng **xuống**, đúng như toạ độ điểm ảnh (pixel). Gốc toạ độ đã được đặt ở tâm bức ảnh.

Một quy trình huấn luyện quay bức ảnh quanh tâm của nó một góc ${{ turn.deg }}^\circ$, **{{ words.turn_sense }}** khi bạn nhìn vào màn hình.
{%- endif %}

![Trên {{ words.turn_medium }} của bạn, $y$ {{ words.turn_y }}. Bên trái: $e_1$, $e_2$ và đường tròn đơn vị; mũi tên xám chỉ cho biết phép quay đi theo chiều nào, không cho biết quay bao xa. Bên phải: điểm $K$.](figure:your_turn)

## Nhiệm vụ

1. Viết ma trận $R$ của phép quay này: ma trận mà $Rx$ là vị trí của điểm $x$ sau phép quay, với mọi $x$.
2. {% if turn.frame == "paper" %}Một điểm được đánh dấu trên tờ giấy{% else %}Một điểm mốc (keypoint) được gán nhãn trong bức ảnh{% endif %} tại $K = ({{ turn.point | join(", ") }})$. Sau phép quay, nó ở đâu?

## Cần nộp

- $R$, từng phần tử như khi bạn viết tay: biểu mẫu có hai hàng, mỗi hàng hai ô.
- Vị trí của $K$ sau phép quay: toạ độ $x$ ở ô trên, toạ độ $y$ ở ô dưới.

Mọi phần tử đều có dạng chính xác, có $\sqrt{3}$ ở những chỗ cần.

## Ghi chú

Một hình phác là toàn bộ phép tính: đường tròn, hai mũi tên trước khi quay và hai mũi tên sau khi quay. Vẽ các trục theo đúng cách trang này vẽ, và quay các mũi tên theo chiều của mũi tên xám.
