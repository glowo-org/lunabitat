---
title: Hai điểm và một ma trận
label_s: "Số $x'^\top F x$ với $F = {{ F | tex }}$, $x = ({{ x1 | join(', ') }})$ và $x' = ({{ x2 | join(', ') }})$"
label_l: "Vectơ $l$ thoả $x'^\top F y = l \cdot y$ với mọi $y$, trong đó $x' = ({{ x2 | join(', ') }})$ giữ nguyên: ba phần tử của nó từ trên xuống dưới"
---
Tích vô hướng (dot product) cũng là một tích ma trận. Chuyển vị (transpose) cột $a$, và hàng $a^\top$ gặp cột $b$: một hàng, một cột, một con số.

$$
a^\top b = a_1 b_1 + a_2 b_2 + \dots + a_n b_n = a \cdot b
$$

Hai bức ảnh của cùng một cảnh dẫn tới một tích như vậy. Một điểm $x$ của ảnh thứ nhất không cho bạn biết cùng điểm đó của cảnh nằm ở đâu trong ảnh thứ hai, nhưng nó cho một **đường thẳng** phải chứa điểm đó. Đường thẳng ấy là $F x$, trong đó $F$ là **ma trận cơ bản (fundamental matrix)** của hai bức ảnh.

![Điểm $x$ của bạn trong ảnh thứ nhất, và đường thẳng $F x$ trong ảnh thứ hai, cạnh điểm $x'$ của bạn. Điểm $x'$ {% if near_brief %}rất gần đường thẳng đó, nhưng không nằm trên nó{% else %}không nằm trên đường thẳng đó{% endif %}.](figure:two_photos)

Điểm và đường thẳng được viết bằng [toạ độ thuần nhất (homogeneous coordinates)](concept:homogeneous-coordinates): điểm $(u, v)$ là vectơ $(u, v, 1)$, và một vectơ $(a, b, c)$ đại diện cho đường thẳng $a u + b v + c = 0$. Vậy $x'$ nằm trên đường thẳng $F x$ đúng khi $x' \cdot (F x) = 0$. Viết thành tích ma trận, số này là

$$
x' \cdot (F x) = x'^\top F x
$$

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
- $l$: ba phần tử của nó từ trên xuống dưới. Phương trình xác định cả độ dài và dấu của nó, nên một bội của nó không được chấp nhận.

<!-- hints -->
Với $l$: trong $x'^\top F y$ bạn được chọn nhân tích nào trước. Chọn cách nào thì $y$ đứng riêng một mình? Và phần đứng trước nó có bao nhiêu hàng, bao nhiêu cột?

<!-- hint -->
$(x'^\top F)\,y$ là một hàng nhân với $y$, và bạn vừa đọc rằng $a^\top b = a \cdot b$. Vậy $l$ phải chứa gì để $l \cdot y$ bằng hàng đó nhân với $y$, với mọi $y$?
<!-- /hints -->
