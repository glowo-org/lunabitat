---
title: Hai điểm và một ma trận
label_s: "Số $x'^\top F x$ với $F = {{ F | tex }}$, $x = ({{ x1 | join(', ') }})$ và $x' = ({{ x2 | join(', ') }})$"
label_l: "Vectơ $l$ thoả $x'^\top F y = l \cdot y$ với mọi $y$, trong đó $x' = ({{ x2 | join(', ') }})$ giữ nguyên: ba phần tử của nó từ trên xuống dưới"
---
## Hai bức ảnh, một ma trận

Chụp hai bức ảnh của cùng một cảnh từ hai chỗ khác nhau. Một điểm $x$ của ảnh thứ nhất là hình của một điểm nào đó trong cảnh. Điểm đó nằm ở đâu trong ảnh thứ hai? Chỉ từ $x$ thì bạn không nói chính xác được. Nhưng bạn nói được nó phải nằm trên **đường thẳng** nào.

Với mỗi cặp ảnh có một ma trận $F$ ba hàng ba cột, gọi là **ma trận cơ bản (fundamental matrix)**, cho bạn đường thẳng này: đó là $F x$.

![Điểm $x$ của bạn trong ảnh thứ nhất, và đường thẳng $F x$ mà nó cho trong ảnh thứ hai, cạnh điểm $x'$ của bạn. Điểm $x'$ của bạn {% if near_brief %}rất gần đường thẳng đó, nhưng không nằm trên nó{% else %}không nằm trên đường thẳng đó{% endif %}, nên hai điểm của bạn không phải hình của cùng một điểm.](figure:two_photos)

Để tính toán với điểm và đường thẳng, hãy viết chúng bằng toạ độ thuần nhất (homogeneous coordinates), như trong *Normals, Areas and Lines Through Points*. Một điểm $(u, v)$ nhận thêm phần tử thứ ba là 1, và trở thành vectơ $(u, v, 1)$. Một vectơ $l = (a, b, c)$ đại diện cho đường thẳng $a u + b v + c = 0$. Khi đó một điểm $x$ nằm trên đường thẳng $l$ đúng khi $l \cdot x = 0$.

Vậy một điểm $x'$ của ảnh thứ hai nằm trên đường thẳng $F x$ đúng khi

$$
x' \cdot (F x) = 0
$$

## Tích vô hướng là một tích ma trận

Lấy hai cột $a$ và $b$ có cùng số phần tử, và chuyển vị (transpose) cột thứ nhất. Giờ $a^\top$ là một hàng. Một hàng nhân một cột là tích ma trận nhỏ nhất có thể: một hàng gặp một cột, và bạn được một con số.

![Một hàng gặp một cột: tích $a^\top b$ có một phần tử, chính là tích vô hướng.](figure:row_times_column)

$$
a^\top b = a_1 b_1 + a_2 b_2 + \dots + a_n b_n = a \cdot b
$$

Vậy $a \cdot b$ và $a^\top b$ là hai cách viết cùng một số. Do đó số của hai bức ảnh là

$$
x' \cdot (F x) = x'^\top F x
$$

một hàng, một ma trận và một cột, gộp lại thành một số.

## Các điểm của bạn

$$
F = {{ F | tex }} \qquad x = {{ x1 | tex }} \qquad x' = {{ x2 | tex }}
$$

## Nhiệm vụ

1. Tính số $s = x'^\top F x$.
2. Giờ giữ nguyên $x'$, và đặt một vectơ $y$ bất kỳ có ba phần tử vào chỗ của $x$. Có đúng một vectơ $l$ thoả

$$
x'^\top F y = l \cdot y \qquad \text{với mọi vectơ } y \text{ có ba phần tử}
$$

Hãy tìm $l$.

## Cần nộp

- $s$: một số.
- $l$: ba phần tử của nó từ trên xuống dưới. Phương trình xác định vectơ này hoàn toàn, kể cả độ dài và dấu, nên một bội của nó không được chấp nhận.
