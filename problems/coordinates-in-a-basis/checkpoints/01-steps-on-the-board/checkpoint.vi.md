---
title: Các bước trên bảng
label_pixel: "Điểm ảnh của điểm $({{ at | join(', ') }})$ trên bảng, với bảng có đỉnh $(0, 0)$ ở điểm ảnh $o = ({{ o | join(', ') }})$ và hai bước $b_1 = {{ b1 | tex }}$, $b_2 = {{ b2 | tex }}$: $x$ của nó ở ô trên, $y$ của nó ở ô dưới"
label_c: "Toạ độ $c$ trên bảng của điểm ảnh $q = ({{ q | join(', ') }})$, vẫn với bảng đó: $c_1$, số bước dọc theo $b_1$, ở ô trên, và $c_2$, số bước dọc theo $b_2$, ở ô dưới"
---
Trên bảng, mỗi điểm được gọi tên bằng **số bước dọc, số bước ngang**, đếm từ đỉnh được đánh dấu, tức là $(0, 0)$. Muốn tới đỉnh $(-1, 2)$ thì lùi 1 bước dọc và đi 2 bước ngang. Điểm $(0.5, 0.5)$ là tâm của một ô vuông.

Trong ảnh, đỉnh $(0, 0)$ nằm ở một điểm ảnh $o$ nào đó, gọi là **gốc (origin)** của bảng. Một bước dọc theo bảng đưa bạn đi một vectơ $b_1$, và một bước ngang qua bảng đưa bạn đi một vectơ $b_2$. Vậy điểm $(c_1, c_2)$ của bảng nằm ở điểm ảnh

$$
o + c_1\,b_1 + c_2\,b_2 = o + Bc
$$

trong đó ma trận $B$ có hai cột là $b_1$ và $b_2$.

![Một ví dụ, với $o = (12, 9)$, $b_1 = (2, 1)$ và $b_2 = (-2, 2)$. Đỉnh $(1, 2)$ của bảng nằm ở điểm ảnh $(12, 9) + 1\,(2, 1) + 2\,(-2, 2) = (10, 14)$.](figure:example_board)

## Toạ độ trong một cơ sở

Hai vectơ của mặt phẳng không nằm trên cùng một đường thẳng là một **cơ sở (basis)** của mặt phẳng: từ $o$ tới mỗi điểm ảnh có đúng một đường đi dọc theo chúng. Hai con số của đường đi đó, $c = (c_1, c_2)$, là **toạ độ (coordinates)** của điểm ảnh **trong cơ sở** $b_1$, $b_2$, đếm từ gốc $o$.

$x$ và $y$ của một điểm ảnh cũng là toạ độ, trong **cơ sở chính tắc (standard basis)** $(1, 0)$, $(0, 1)$. Vậy một điểm có hai địa chỉ: đỉnh xanh lục là $(10, 14)$ trong ảnh và $(1, 2)$ trên bảng.

## Nhiệm vụ

Bảng của bạn:

$$
o = ({{ o | join(', ') }}) \qquad b_1 = {{ b1 | tex }} \qquad b_2 = {{ b2 | tex }}
$$

![Bảng của bạn trong ảnh: gốc $o$, hai bước của nó, và điểm ảnh $q$. Lưới của bảng không được vẽ.](figure:your_board)

1. Tìm điểm ảnh của điểm $({{ at | join(', ') }})$ trên bảng.
2. Tìm toạ độ trên bảng của điểm ảnh $q = ({{ q | join(', ') }})$: các số sao cho $o + c_1\,b_1 + c_2\,b_2 = q$. Một điểm ảnh có thể nằm giữa các đỉnh, nên hai số này có thể là phân số.

## Cần nộp

- Điểm ảnh của câu thứ nhất: $x$ của nó ở ô trên, $y$ của nó ở ô dưới.{% if board == 'centre' %} Toạ độ của điểm ảnh này có thể lẻ một nửa: hãy gõ `27/2` hoặc `13.5`.{% endif %}
- Toạ độ $c$ của câu thứ hai: $c_1$ ở ô trên, $c_2$ ở ô dưới. Phân số thì cứ gõ nguyên dạng, ví dụ `7/3`.
