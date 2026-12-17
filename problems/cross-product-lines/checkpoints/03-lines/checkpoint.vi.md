---
title: Các đường thẳng trong một bức ảnh
label_line: "{% if mode == 'join_first' %}Đường thẳng $l$ đi qua các điểm ảnh $P = ({{ P | join(', ') }})$ và $Q = ({{ Q | join(', ') }})${% else %}Đường thẳng $l$ đi qua $X$ và điểm ảnh $R = ({{ R | join(', ') }})${% endif %}, dưới dạng vectơ $(a, b, c)$ từ trên xuống dưới. Mọi bội khác không đều được chấp nhận"
label_point: "{% if mode == 'join_first' %}Điểm ảnh nơi $l$ cắt đường thẳng $m$ (${{ eq_m }}$){% else %}Điểm ảnh $X$ nơi hai đường thẳng $m$ (${{ eq_m }}$) và $k$ (${{ eq_k }}$) cắt nhau{% endif %}, với $x$ ở ô trên và $y$ ở ô dưới"
label_far: "$m \times n$ với các đường thẳng $m$ (${{ eq_m }}$) và $n$ (${{ eq_n }}$), ba thành phần từ trên xuống dưới. Mọi bội khác không đều được chấp nhận"
---
## Ba con số cho một điểm ảnh, ba con số cho một đường thẳng

Một đường thẳng trong ảnh là tập các điểm ảnh $(x, y)$ thoả

$$
a x + b y + c = 0
$$

Ba con số mô tả nó, nên hãy viết đường thẳng thành một vectơ: $l = (a, b, c)$. Giờ thêm cho mỗi điểm ảnh một thành phần thứ ba, bằng 1: điểm ảnh $(x, y)$ trở thành $p = (x, y, 1)$. Khi đó phương trình đường thẳng là một tích vô hướng,

$$
l \cdot p = a x + b y + c
$$

và **điểm ảnh nằm trên đường thẳng khi và chỉ khi $l \cdot p = 0$**.

Đây là **toạ độ thuần nhất** (homogeneous coordinates). Trong đó, mọi bội khác không của một vectơ, kể cả bội âm, đều biểu diễn cùng một đường thẳng hoặc cùng một điểm ảnh.

- $(2a, 2b, 2c)$ là cùng đường thẳng với $(a, b, c)$: một phương trình nhân 2 vẫn có cùng nghiệm.
- $(2x, 2y, 2)$ nằm trên đúng những đường thẳng mà $(x, y, 1)$ nằm trên, nên nó biểu diễn cùng điểm ảnh. Để đọc điểm ảnh từ một vectơ $(X, Y, W)$, hãy chia cho thành phần cuối: điểm ảnh là $\left(\tfrac{X}{W}, \tfrac{Y}{W}\right)$.

Bạn có thể thấy lý do trong không gian. Đặt bức ảnh lên mặt phẳng $z = 1$, để điểm ảnh $(x, y)$ nằm tại điểm $(x, y, 1)$. Mọi bội của vectơ đó nằm trên cùng một tia xuất phát từ gốc toạ độ, và tia đó gặp bức ảnh tại đúng điểm ảnh ấy.

![Điểm ảnh $(2, 1)$ nằm tại $(2, 1, 1)$ trên mặt phẳng $z = 1$. Điểm $(4, 2, 2)$ nằm trên cùng tia từ gốc toạ độ, nên nó biểu diễn cùng điểm ảnh.](figure:ray)

## Nối và cắt

Tích có hướng của hai vectơ vuông góc với cả hai: tích vô hướng của nó với mỗi vectơ đều bằng 0. Trong toạ độ thuần nhất, "tích vô hướng bằng 0" nghĩa là "nằm trên". Vậy:

- **Đường thẳng đi qua hai điểm ảnh** $p$ và $q$ là $l = p \times q$. Thật vậy, $l \cdot p = 0$ và $l \cdot q = 0$: cả hai điểm ảnh đều nằm trên nó.
- **Điểm ảnh nằm trên hai đường thẳng** $l$ và $m$ là $x = l \times m$. Thật vậy, $l \cdot x = 0$ và $m \cdot x = 0$: nó nằm trên cả hai. Tích có hướng thường không kết thúc bằng 1, nên bạn chỉ thấy điểm ảnh sau khi chia cho thành phần cuối.

![Các điểm ảnh $p = (1, 2, 1)$ và $q = (3, 3, 1)$ của ví dụ bên dưới, cùng các tia của chúng. Hai tia tạo thành một mặt phẳng đi qua gốc toạ độ (màu tím), và $l = p \times q$ vuông góc với mặt phẳng đó. Mặt phẳng ấy cắt bức ảnh theo đường thẳng đi qua hai điểm ảnh (màu xanh lục).](figure:join_in_space)

## Các đường thẳng của bạn

Như ở checkpoint 2, một điểm ảnh là $(x, y)$ với $x$ hướng sang phải và $y$ hướng xuống, nhưng không đáp số nào ở đây phụ thuộc vào chiều của $y$. Điểm hai đường thẳng cắt nhau không nhất thiết là một điểm ảnh nguyên, hay nằm trong bức ảnh: toạ độ của nó có thể là phân số, hoặc số âm.

{% if mode == "join_first" -%}
Đề cho hai điểm ảnh và hai đường thẳng. Đường thẳng $m$ là ${{ eq_m }}$, và đường thẳng $n$ là ${{ eq_n }}$:

$$
P = ({{ P | join(', ') }}) \qquad Q = ({{ Q | join(', ') }}) \qquad m = {{ line_m | tex }} \qquad n = {{ line_n | tex }}
$$
{%- else -%}
Đề cho ba đường thẳng và một điểm ảnh. Đường thẳng $m$ là ${{ eq_m }}$, đường thẳng $k$ là ${{ eq_k }}$, và đường thẳng $n$ là ${{ eq_n }}$:

$$
m = {{ line_m | tex }} \qquad k = {{ line_k | tex }} \qquad n = {{ line_n | tex }} \qquad R = ({{ R | join(', ') }})
$$
{%- endif %}

![Các đường thẳng và {% if mode == "join_first" %}các điểm ảnh{% else %}điểm ảnh{% endif %} của bạn trên màn hình, $y$ hướng xuống. Hình vuông xám là bức ảnh, các điểm ảnh từ 0 đến 9. Đường thẳng $n$ là nét đứt.](figure:your_lines)

Hai đường thẳng $m$ và $n$ không có điểm ảnh chung nào, vậy mà tích có hướng $m \times n$ vẫn tồn tại.

## Nhiệm vụ

{% if mode == "join_first" -%}
1. Tìm đường thẳng $l$ đi qua $P$ và $Q$.
2. Tìm điểm ảnh nơi $l$ cắt $m$.
{%- else -%}
1. Tìm điểm ảnh $X$ nơi $m$ và $k$ cắt nhau.
2. Tìm đường thẳng $l$ đi qua $X$ và $R$.
{%- endif %}
3. Tính $m \times n$.

## Cần nộp

{% if mode == "join_first" -%}
- Đường thẳng $l$: vectơ $(a, b, c)$ của nó, từ trên xuống dưới. Mọi bội khác không của nó đều được chấp nhận.
- Điểm ảnh nơi $l$ cắt $m$: $x$ ở ô trên, $y$ ở ô dưới.
{%- else -%}
- Điểm ảnh $X$: $x$ ở ô trên, $y$ ở ô dưới.
- Đường thẳng $l$: vectơ $(a, b, c)$ của nó, từ trên xuống dưới. Mọi bội khác không của nó đều được chấp nhận.
{%- endif %}
- $m \times n$: ba thành phần, từ trên xuống dưới. Ở đây cũng vậy, mọi bội khác không đều được chấp nhận.

## Ví dụ

Các số khác. Đường thẳng đi qua $P = (1, 2)$ và $Q = (3, 3)$ là

$$
\begin{bmatrix} 1 \\ 2 \\ 1 \end{bmatrix} \times \begin{bmatrix} 3 \\ 3 \\ 1 \end{bmatrix} = \begin{bmatrix} 2 \cdot 1 - 1 \cdot 3 \\ 1 \cdot 3 - 1 \cdot 1 \\ 1 \cdot 3 - 2 \cdot 3 \end{bmatrix} = \begin{bmatrix} -1 \\ 2 \\ -3 \end{bmatrix}
$$

tức đường thẳng $-x + 2y - 3 = 0$. Kiểm tra: $-1 + 4 - 3 = 0$ với $P$, và $-3 + 6 - 3 = 0$ với $Q$. Đường thẳng này cắt đường thẳng $x + y - 9 = 0$ tại

$$
\begin{bmatrix} -1 \\ 2 \\ -3 \end{bmatrix} \times \begin{bmatrix} 1 \\ 1 \\ -9 \end{bmatrix} = \begin{bmatrix} -15 \\ -12 \\ -3 \end{bmatrix}
$$

Chia cho $-3$, bạn được điểm ảnh $(5, 4)$. Kiểm tra: $-5 + 8 - 3 = 0$ và $5 + 4 - 9 = 0$.

## Ghi chú

{% if mode == "join_first" -%}
Bội nào của $l$ cũng dùng được trong tích có hướng thứ hai: nếu các thành phần của $p \times q$ có ước chung, bạn có thể chia bớt trước.
{%- else -%}
Để tìm đường thẳng đi qua $X$ và $R$, bạn cần $X$ dưới dạng vectơ ba thành phần. Tích có hướng $m \times k$ đã là một vectơ như vậy, trước khi chia: mọi bội của nó đều biểu diễn cùng điểm ảnh.
{%- endif %}
