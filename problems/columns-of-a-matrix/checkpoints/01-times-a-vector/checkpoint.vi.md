---
title: Ma trận nhân vectơ
label_Ax: "$Ax$ với $A = {{ A | tex }}$ và $x = {{ x | tex }}$: phần tử thứ nhất ở ô trên, phần tử thứ hai ở ô dưới"
label_Ae: "$A e_{{ k }}$ với cùng $A$ đó và $e_{{ k }} = {{ ek | tex }}$"
---
Một **ma trận (matrix)** là một bảng số hình chữ nhật. Hãy đọc nó theo từng **cột (column)**: mỗi cột là một vectơ, nên mỗi cột là một mũi tên.

$$
A = \begin{bmatrix} 2 & 1 \\ -1 & 3 \end{bmatrix} \qquad a_1 = \begin{bmatrix} 2 \\ -1 \end{bmatrix} \qquad a_2 = \begin{bmatrix} 1 \\ 3 \end{bmatrix}
$$

Để **nhân (multiply)** $A$ với một vectơ $x$, bạn đi $x_1$ bước dọc theo mũi tên thứ nhất, rồi $x_2$ bước dọc theo mũi tên thứ hai. Chỗ bạn dừng lại là $Ax$. Vậy $Ax$ là một tổ hợp tuyến tính của các cột, và các phần tử của $x$ là hệ số, mỗi cột một hệ số:

$$
A x = x_1\,a_1 + x_2\,a_2 \qquad \text{với} \quad x = \begin{bmatrix} x_1 \\ x_2 \end{bmatrix}
$$

![Trái: hai cột của ví dụ. Phải: $Ax$ với $x = (3, -2)$. Ba bước dọc theo $a_1$, rồi hai bước lùi dọc theo $a_2$, vì $-2$ là số âm.](figure:example_walk)

Với $x = (3, -2)$, đường đi trong hình viết bằng số là:

$$
3 \begin{bmatrix} 2 \\ -1 \end{bmatrix} - 2 \begin{bmatrix} 1 \\ 3 \end{bmatrix} = \begin{bmatrix} 6 \\ -3 \end{bmatrix} - \begin{bmatrix} 2 \\ 6 \end{bmatrix} = \begin{bmatrix} 4 \\ -9 \end{bmatrix}
$$

## Nhiệm vụ

Ma trận và vectơ của bạn:

$$
A = {{ A | tex }} \qquad x = {{ x | tex }}
$$

![Hai cột của ma trận $A$ của bạn, vẽ thành mũi tên.](figure:your_columns)

Câu hỏi thứ hai dùng vectơ $e_{{ k }} = ({{ ek | join(", ") }})$, tức là đi một bước {% if k == 1 %}sang phải và không đi lên{% else %}lên trên và không đi sang phải{% endif %}.

1. Tính $Ax$.
2. Tính $A e_{{ k }}$.

## Cần nộp

Hai vectơ, mỗi vectơ có phần tử thứ nhất ở ô trên và phần tử thứ hai ở ô dưới.
