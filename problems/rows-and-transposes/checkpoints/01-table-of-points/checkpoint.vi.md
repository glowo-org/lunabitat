---
title: Một bảng điểm
label_Q: "Bảng $Q$ có hàng $i$ là điểm $M p_i$, với $M = {{ M | tex }}$ và các điểm $p_1, p_2, p_3$ nằm trong các hàng của $P = {{ P | tex }}$: mỗi hàng một điểm, $x$ bên trái và $y$ bên phải"
---
Một bảng với mỗi hàng một điểm là một ma trận. Vậy một tích của hai ma trận có thể đưa mọi điểm của bảng qua một ánh xạ (map) cùng một lúc. Để làm vậy bạn cần hai định nghĩa.

**Tích $AB$.** Phần tử của nó ở hàng $i$, cột $j$ là tích vô hướng (dot product) của hàng $i$ của $A$ và cột $j$ của $B$.

![Hàng 1 của $A$ (xanh lam) gặp cột 2 của $B$ (cam): tích vô hướng của chúng là phần tử ở hàng 1, cột 2 của $AB$ (tím).](figure:product_example)

Một hàng của $A$ gặp một cột của $B$, nên hai bên phải có cùng số phần tử. $AB$ có số hàng của $A$ và số cột của $B$. Một vectơ là một ma trận có một cột, và $Ax$ chính là tích này.

**Chuyển vị (transpose) $A^\top$** là $A$ với các hàng được viết thành cột:

$$
\begin{bmatrix} 1 & 2 & 3 \\ 4 & 5 & 6 \end{bmatrix}^\top = \begin{bmatrix} 1 & 4 \\ 2 & 5 \\ 3 & 6 \end{bmatrix}
$$

Vậy một điểm $p$, vốn là một cột, trở thành hàng $p^\top$.

## Bảng của bạn

$$
M = {{ M | tex }} \qquad P = {{ P | tex }}
$$

$M$ là ma trận của một ánh xạ của mặt phẳng: nó đưa điểm $p$, viết thành cột, tới $Mp$. Hàng $i$ của $P$ là $p_i^\top$, tức điểm $p_i$ viết thành hàng.

![Bảng $P$ của bạn, mỗi hàng một điểm, và ba điểm của nó trên mặt phẳng.](figure:your_table)

## Nhiệm vụ

Đưa mọi điểm của bảng qua ánh xạ: tính bảng $Q$, xếp giống như $P$, có hàng $i$ là điểm $M p_i$.

## Cần nộp

$Q$, ba hàng, mỗi hàng hai ô: hàng $i$ chứa điểm $M p_i$, với $x$ bên trái và $y$ bên phải.

<!-- hints -->
Một tích có thể đưa cả bảng qua ánh xạ. Để tìm nó, hãy viết một số của $Q$, toạ độ $x$ của $M p_1$, thành một tích vô hướng. Các số của nó nằm ở đâu trong $M$ và trong $P$? Còn tích $AB$ lấy gì ở mỗi bên?

<!-- hint -->
Hàng $i$ của một tích đến từ hàng $i$ của thừa số bên trái. Hàng $i$ của $Q$ đến từ điểm nằm ở hàng $i$ của $P$. Vậy ma trận nào đứng bên trái? Và các cột của ma trận kia phải là gì?
<!-- /hints -->

## Ghi chú

Bạn có thể làm từng điểm một. numpy thì không: nó tính cả $Q$ từ $P$ bằng một tích của hai ma trận. Hãy tìm ra đó là tích nào trước khi nộp.
