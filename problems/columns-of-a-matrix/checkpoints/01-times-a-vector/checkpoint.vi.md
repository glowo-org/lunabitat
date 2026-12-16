---
title: Ma trận nhân vectơ
label_Ax: "$Ax$ với $A = {{ A | tex }}$ và $x = {{ x | tex }}$: phần tử thứ nhất ở ô trên, phần tử thứ hai ở ô dưới"
label_Ae: "$A e_{{ k }}$ với cùng $A$ đó và $e_{{ k }} = {{ ek | tex }}$"
---
Một **ma trận (matrix)** là một hình chữ nhật gồm các con số. Ma trận này có hai hàng và hai cột:

$$
A = \begin{bmatrix} 2 & 1 \\ -1 & 3 \end{bmatrix}
$$

Đừng đọc nó từng hàng một, như đọc một dòng chữ. Hãy đọc từng **cột (column)** một. Mỗi cột là một vectơ, nên mỗi cột là một mũi tên:

$$
a_1 = \begin{bmatrix} 2 \\ -1 \end{bmatrix} \qquad a_2 = \begin{bmatrix} 1 \\ 3 \end{bmatrix}
$$

Giờ lấy một vectơ $x$ có hai phần tử. Để **nhân (multiply)** $A$ với $x$, bạn đi $x_1$ bước dọc theo mũi tên thứ nhất, rồi $x_2$ bước dọc theo mũi tên thứ hai. Chỗ bạn dừng lại là $Ax$.

![Trái: hai cột của ví dụ, vẽ thành mũi tên. Phải: $Ax$ với $x = (3, -2)$. Ba bước dọc theo $a_1$, rồi hai bước lùi dọc theo $a_2$, vì $-2$ là số âm.](figure:example_walk)

Bạn đã biết cách đi này rồi. Nó là một tổ hợp tuyến tính (linear combination) của các cột, và các phần tử của $x$ là hệ số của nó:

$$
A x = x_1\,a_1 + x_2\,a_2 \qquad \text{với} \quad x = \begin{bmatrix} x_1 \\ x_2 \end{bmatrix}
$$

Vậy $x$ cần một phần tử cho mỗi cột của $A$, và kết quả $Ax$ lại là một vectơ có hai phần tử. Đây là đường đi trong hình, viết bằng số, với $x = (3, -2)$ (viết thành hàng cho gọn):

$$
3 \begin{bmatrix} 2 \\ -1 \end{bmatrix} - 2 \begin{bmatrix} 1 \\ 3 \end{bmatrix} = \begin{bmatrix} 6 \\ -3 \end{bmatrix} - \begin{bmatrix} 2 \\ 6 \end{bmatrix} = \begin{bmatrix} 4 \\ -9 \end{bmatrix}
$$

## Nhiệm vụ

Ma trận và vectơ của bạn:

$$
A = {{ A | tex }} \qquad x = {{ x | tex }}
$$

![Hai cột của $A$ của bạn, vẽ thành mũi tên.](figure:your_columns)

Câu hỏi thứ hai dùng vectơ

$$
e_{{ k }} = {{ ek | tex }}
$$

vectơ này đi một bước {% if k == 1 %}sang phải và không bước nào lên trên{% else %}lên trên và không bước nào sang phải{% endif %}.

1. Tính $Ax$.
2. Tính $A e_{{ k }}$.

## Cần nộp

Hai vectơ $Ax$ và $A e_{{ k }}$, mỗi vectơ có phần tử thứ nhất ở ô trên và phần tử thứ hai ở ô dưới.
