---
title: Các bước trên bảng
label_pixel: "Điểm ảnh của điểm $({{ at | join(', ') }})$ trên bảng, với bảng có đỉnh $(0, 0)$ ở điểm ảnh $o = ({{ o | join(', ') }})$ và hai bước $b_1 = {{ b1 | tex }}$, $b_2 = {{ b2 | tex }}$: $x$ của nó ở ô trên, $y$ của nó ở ô dưới"
label_c: "Toạ độ $c$ trên bảng của điểm ảnh $q = ({{ q | join(', ') }})$, vẫn với bảng đó: $c_1$, số bước dọc theo $b_1$, ở ô trên, và $c_2$, số bước dọc theo $b_2$, ở ô dưới"
---
Hãy nhìn lại cái bảng ở trang đầu, lần này cùng với các con số của nó.

![Bảng ví dụ trong ảnh. Đỉnh được đánh dấu của nó nằm ở điểm ảnh $o = (12, 9)$. Một bước dọc theo bảng là $b_1$, và một bước ngang qua bảng là $b_2$. Đường đi dẫn tới đỉnh $(1, 2)$ của bảng: một bước dọc theo $b_1$, rồi hai bước dọc theo $b_2$.](figure:example_board)

## Từ bảng sang ảnh

Cái bảng gọi tên các điểm của nó theo cách riêng: **số bước dọc, số bước ngang**, đếm từ đỉnh được đánh dấu ở giữa bảng. Đỉnh đó là $(0, 0)$. Đỉnh $(1, 2)$ cách 1 bước dọc và 2 bước ngang. Đỉnh $(-1, 2)$ cách 1 bước lùi và 2 bước ngang.

Trong ảnh, đỉnh $(0, 0)$ nằm ở một điểm ảnh $o$ nào đó. Hãy gọi nó là **gốc (origin)** của bảng. Một bước dọc theo bảng đưa bạn đi một vectơ $b_1$, và một bước ngang qua bảng đưa bạn đi một vectơ $b_2$. Trên bảng ví dụ

$$
o = (12, 9) \qquad b_1 = \begin{bmatrix} 2 \\ 1 \end{bmatrix} \qquad b_2 = \begin{bmatrix} -2 \\ 2 \end{bmatrix}
$$

Vậy điểm $(c_1, c_2)$ của bảng nằm ở điểm ảnh

$$
o + c_1\,b_1 + c_2\,b_2
$$

Với đỉnh $(1, 2)$ trong hình, đó là

$$
\begin{bmatrix} 12 \\ 9 \end{bmatrix} + 1 \begin{bmatrix} 2 \\ 1 \end{bmatrix} + 2 \begin{bmatrix} -2 \\ 2 \end{bmatrix} = \begin{bmatrix} 10 \\ 14 \end{bmatrix}
$$

Bạn đã biết đường đi này. Nó là một tổ hợp tuyến tính của $b_1$ và $b_2$, như trong *Mixing Two Colours*. Nó cũng là một ma trận nhân với một vectơ, như trong *Where the Basis Lands*: đặt hai bước cạnh nhau làm hai cột của một ma trận $B$, và đường đi là $Bc$.

$$
B = \begin{bmatrix} 2 & -2 \\ 1 & 2 \end{bmatrix} \qquad \text{điểm ảnh} = o + Bc
$$

Các số $c_1$ và $c_2$ không nhất thiết là số nguyên. Điểm $(0.5, 0.5)$ của bảng là tâm của một ô vuông: nửa bước dọc, nửa bước ngang.

## Cơ sở, và toạ độ trong cơ sở

Hai vectơ của mặt phẳng không nằm trên cùng một đường thẳng được gọi là một **cơ sở (basis)** của mặt phẳng. *Mixing Two Colours* đã cho thấy một cặp như vậy làm được gì: lưới nghiêng của chúng phủ kín cả mặt phẳng, và mỗi điểm có đúng một vị trí trên lưới. Cho lưới bắt đầu ở $o$, bạn có hai sự thật.

- Mọi điểm ảnh đều tới được từ $o$ bằng một đường đi dọc theo $b_1$ và $b_2$.
- Chỉ có một đường đi dẫn tới đó.

Hai con số của đường đi đó, $c = (c_1, c_2)$, là **toạ độ (coordinates)** của điểm ảnh **trong cơ sở** $b_1$, $b_2$, đếm từ gốc $o$.

$x$ và $y$ của một điểm ảnh cũng là toạ độ cùng loại. Chúng đếm số bước dọc theo $e_1 = (1, 0)$ và $e_2 = (0, 1)$ từ góc của bức ảnh. Hai vectơ này là **cơ sở chính tắc (standard basis)**. Vậy một điểm có hai địa chỉ: đỉnh xanh lục là $(10, 14)$ đối với bức ảnh và $(1, 2)$ đối với cái bảng. Không địa chỉ nào đúng hơn địa chỉ nào. Mỗi địa chỉ hợp với một lưới khác nhau.

## Từ ảnh sang bảng

Bây giờ là chiều ngược lại. Một bộ dò báo về một điểm ảnh $q$. Nó nằm ở đâu trên bảng? Lần này điểm ảnh đã biết và $c$ là ẩn số:

$$
o + c_1\,b_1 + c_2\,b_2 = q \qquad \text{hay} \qquad Bc = q - o
$$

Hãy làm theo hai bước.

1. Bỏ gốc đi. Vectơ $q - o$ là đường từ đỉnh được đánh dấu tới điểm ảnh.
2. Tìm hai hệ số của đường đó, như trong *Mixing Two Colours*: các phần tử $x$ cho một phương trình, và các phần tử $y$ cho một phương trình nữa.

Trên bảng ví dụ, lấy điểm ảnh $q = (17, 10)$. Đường tới nó là $q - o = (5, 1)$, và hai phương trình là

$$
2c_1 - 2c_2 = 5 \qquad c_1 + 2c_2 = 1
$$

Cộng chúng lại: $3c_1 = 6$, nên $c_1 = 2$. Khi đó phương trình thứ hai cho $c_2 = -\tfrac{1}{2}$. Điểm ảnh cách 2 bước dọc và nửa bước lùi theo chiều ngang: nằm chính giữa hai đỉnh $(2, -1)$ và $(2, 0)$.

Luôn kiểm tra bằng cách đi xuôi lại: $(12, 9) + 2\,(2, 1) - \tfrac{1}{2}\,(-2, 2) = (17, 10)$.

## Nhiệm vụ

Bảng của bạn:

$$
o = ({{ o | join(', ') }}) \qquad b_1 = {{ b1 | tex }} \qquad b_2 = {{ b2 | tex }}
$$

![Bảng của bạn trong ảnh: gốc $o$, hai bước của nó, và điểm ảnh $q$. Lưới của bảng không được vẽ.](figure:your_board)

1. Tìm điểm ảnh của điểm $({{ at | join(', ') }})$ trên bảng.{% if board == 'centre' %} Đó là tâm của một ô vuông.{% endif %}
2. Tìm toạ độ trên bảng của điểm ảnh $q = ({{ q | join(', ') }})$. Một điểm ảnh có thể nằm giữa các đỉnh, nên toạ độ có thể là phân số.

## Cần nộp

- Điểm ảnh của câu hỏi thứ nhất: $x$ của nó ở ô trên, $y$ của nó ở ô dưới.{% if board == 'centre' %} Một toạ độ của điểm ảnh này có thể là số bán nguyên: hãy gõ nó là `27/2` hoặc `13.5`.{% endif %}
- Toạ độ $c$ của câu hỏi thứ hai: $c_1$ ở ô trên, $c_2$ ở ô dưới. Phân số thì gõ đúng như nó, ví dụ `7/3`.
