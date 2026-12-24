---
title: Hệ phương trình chuẩn
label_N: "$A^\top A$ cho bốn điểm của bạn, trong đó hàng $i$ của $A$ là $(x_i, 1)$"
label_r: "$A^\top b$, trong đó $b$ chứa bốn giá trị $y_i$ của bạn: thành phần thứ nhất ở ô trên, thành phần thứ hai ở ô dưới"
---
Một bộ dò cạnh (edge detector) đi dọc xuống theo bốn cột của một bức ảnh chụp mặt đường. Ở mỗi cột $x_i$, nó báo lại hàng $y_i$ nơi nó gặp mép của một vạch kẻ làn đường:

![Bốn điểm cạnh của bạn trong ảnh, mỗi điểm kèm toạ độ $(x, y)$: $x$ hướng sang phải, $y$ hướng **xuống**.](figure:edge_points)

Đúng ra mép vạch kẻ phải là một đường thẳng $y = m\,x + q$, với hệ số góc (slope) $m$ và tung độ gốc (intercept) $q$, tức hàng mà đường thẳng cắt cột $x = 0$. Mỗi điểm cho một phương trình, $m\,x_i + q = y_i$. Vậy là có bốn phương trình cho hai ẩn, và không đường thẳng nào thoả mãn được cả bốn.

## Mỗi phép đo một hàng, mỗi ẩn một cột

Hãy viết các phương trình thành một phương trình ma trận $A\,w = b$, với các ẩn nằm trong vectơ $w = (m, q)$. Khi đó hàng $i$ của $A$ là $(x_i, 1)$, vì phương trình là $x_i\,m + 1\,q = y_i$:

![Một trường hợp nhỏ hơn, với ba điểm $(0, 1)$, $(1, 1)$ và $(2, 4)$. Cột thứ nhất của $A$ nhân với $m$ và chứa các $x_i$ (xanh dương). Cột thứ hai nhân với $q$ và chỉ chứa số 1 (cam). Vectơ $b$ chứa các $y_i$ đo được.](figure:example_system)

Phần dư (leftover) là $e = b - A\,w$, mỗi điểm một thành phần. Ở checkpoint 1 chỉ có một cột là $a$, và phần dư ngắn nhất trực giao (orthogonal) với cột đó. Khi có nhiều cột hơn, quy tắc vẫn vậy:

**Phần dư ngắn nhất khi nó trực giao với mọi cột của $A$.**

Các hàng của $A^\top$ là các cột của $A$, nên nhân với $A^\top$ là tính mọi tích vô hướng đó cùng một lúc: $A^\top (b - A\,w) = 0$. Khai triển ra, bạn có **hệ phương trình chuẩn (normal equations)** ("normal" là một từ cũ có nghĩa là "vuông góc"):

$$
A^\top A\,w = A^\top b
$$

## Cần nộp

Hai vế của hệ phương trình chuẩn cho bốn điểm của bạn, với các ẩn theo thứ tự $(m, q)$. Chưa cần giải hệ.

- $A^\top A$, từng phần tử như khi bạn viết trên giấy.
- $A^\top b$: thành phần thứ nhất ở ô trên, thành phần thứ hai ở ô dưới.
