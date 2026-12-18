---
title: Thừa một hướng
label_dep: "Hai số $\alpha$ và $\beta$ sao cho $b_3 = \alpha\,b_1 + \beta\,b_2$, với $b_1 = {{ b1 | tex }}$, $b_2 = {{ b2 | tex }}$ và $b_3 = {{ b3 | tex }}$: $\alpha$ ở ô trên, $\beta$ ở ô dưới"
label_recipe: "Cách đi $(r_1, r_2, r_3)$ sao cho $q - o = r_1\,b_1 + r_2\,b_2 + r_3\,b_3$ và $r_3 = {{ t }}$, với $o = ({{ o | join(', ') }})$ và $q = ({{ q | join(', ') }})$: $r_1$ ở ô trên, $r_2$ ở ô giữa, $r_3$ ở ô dưới"
---
Không gì ngăn bạn đặt tên cho một bước thứ ba. Giả sử một hoạ tiết thứ hai trên bảng, hoặc một bộ dò, cho bạn thêm một mũi tên nữa, $b_3$. Hãy xem nó làm gì với các địa chỉ.

Trên bảng ví dụ của checkpoint 1, lấy bước thứ ba này:

$$
b_1 = \begin{bmatrix} 2 \\ 1 \end{bmatrix} \qquad b_2 = \begin{bmatrix} -2 \\ 2 \end{bmatrix} \qquad b_3 = \begin{bmatrix} -2 \\ 5 \end{bmatrix}
$$

## Một đường đi chẳng tới đâu

Hãy nhìn hình. Một bước dọc theo $b_1$ và hai bước dọc theo $b_2$ dẫn tới cùng một đỉnh với một bước dọc theo $b_3$.

![Bảng ví dụ. Một bước dọc theo $b_1$, hai bước dọc theo $b_2$, rồi một bước lùi dọc theo $b_3$: đường đi quay về $o$.](figure:example_loop)

Viết thành công thức:

$$
b_3 = b_1 + 2\,b_2 \qquad \text{hay} \qquad b_1 + 2\,b_2 - b_3 = 0
$$

Dạng thứ hai là một đường đi kết thúc ở đúng chỗ nó bắt đầu: một vòng kín. Các vectơ cho phép một vòng kín như vậy được gọi là **phụ thuộc tuyến tính (linearly dependent)**. Nói bằng lời: có một tổ hợp của chúng cho ra vectơ không, mà không phải mọi hệ số của nó đều bằng 0.

Nếu tổ hợp duy nhất cho ra vectơ không là tổ hợp có mọi hệ số bằng 0, thì các vectơ **độc lập tuyến tính (linearly independent)**. Khi đó không vectơ nào là tổ hợp của các vectơ còn lại. Hai vectơ không nằm trên cùng một đường thẳng thì độc lập.

Trong mặt phẳng, ba vectơ luôn phụ thuộc. Lý do là thế này: $b_1$ và $b_2$ là một cơ sở, nên chúng tới được mọi vectơ của mặt phẳng, và $b_3$ là một trong số đó.

## Một vòng kín làm gì với một địa chỉ

Ở checkpoint 1, điểm ảnh ví dụ $q = (17, 10)$ có toạ độ $(2, -\tfrac{1}{2})$:

$$
q - o = 2\,b_1 - \tfrac{1}{2}\,b_2
$$

Bây giờ hãy đòi một đường đi tới cùng điểm ảnh đó mà có một bước dọc theo $b_3$. Bước đó bằng đúng $b_1 + 2\,b_2$, nên hãy bớt chừng ấy khỏi đường đi cũ:

$$
q - o = (2 - 1)\,b_1 + \left(-\tfrac{1}{2} - 2\right) b_2 + 1\,b_3 = b_1 - \tfrac{5}{2}\,b_2 + b_3
$$

Kiểm tra: $(2, 1) - \tfrac{5}{2}\,(-2, 2) + (-2, 5) = (5, 1)$, và đó là $q - o$.

Vậy điểm ảnh có cách đi thứ hai, $(1, -\tfrac{5}{2}, 1)$, bên cạnh cách thứ nhất, $(2, -\tfrac{1}{2}, 0)$. Mỗi số bước dọc theo $b_3$ lại cho một cách đi khác. Với ba bước trong mặt phẳng, một điểm ảnh không còn chỉ có một địa chỉ.

## Nhiệm vụ

Bảng của bạn ở checkpoint 1, thêm một bước thứ ba:

$$
o = ({{ o | join(', ') }}) \qquad b_1 = {{ b1 | tex }} \qquad b_2 = {{ b2 | tex }} \qquad b_3 = {{ b3 | tex }}
$$

Điểm ảnh vẫn là $q = ({{ q | join(', ') }})$. Ở checkpoint 1 bạn đã tìm được toạ độ của nó trong cơ sở $b_1$, $b_2$: $c = ({{ k1.c | join(', ') }})$.

![Bảng của bạn với ba bước của nó, và điểm ảnh $q$.](figure:your_three)

1. Viết bước thứ ba qua hai bước đầu: tìm $\alpha$ và $\beta$ sao cho $b_3 = \alpha\,b_1 + \beta\,b_2$.
2. Tìm cách đi tới $q$ có đúng {{ t | abs }} bước {{ 'lùi ' if t < 0 else '' }}dọc theo $b_3$: hai số $r_1$ và $r_2$ sao cho $q - o = r_1\,b_1 + r_2\,b_2 {{ k2.t_term }}$.{% if t < 0 %} Một bước lùi tính là $-1$, nên $r_3 = {{ t }}$.{% endif %}

## Cần nộp

- $\alpha$ ở ô trên và $\beta$ ở ô dưới.
- Cách đi: $r_1$ ở ô trên, $r_2$ ở ô giữa và $r_3 = {{ t }}$ ở ô dưới. Hãy gõ cả $r_3$, dù nó đã được cho.

Phân số thì gõ đúng như nó, ví dụ `7/3`.
