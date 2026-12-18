---
title: Điều phương pháp ghi nhớ
label_T: "Ma trận $T$ với $A = QT$, cho $A = {{ k2.A | tex }}$ và $Q = {{ k2.Q | tex }}$: hai hàng, mỗi hàng hai ô, từng phần tử như khi bạn viết trên giấy"
label_y: "Toạ độ $y$ của $b = {{ k3.recipe }} = {{ k3.b | tex }}$ trong khung $q_1$, $q_2$, sao cho $b = y_1\,q_1 + y_2\,q_2$: $y_1$ ở ô trên, $y_2$ ở ô dưới"
---
## Từ khung trở lại các mũi tên

Gram–Schmidt đi từ $a_1$ và $a_2$ tới $q_1$ và $q_2$. Bây giờ hãy đi theo chiều ngược lại. $a_1$ và $a_2$ được tạo từ $q_1$ và $q_2$ như thế nào?

Hãy đọc các bước theo chiều ngược.

- Bước 1 là $q_1 = a_1 / \lVert a_1 \rVert$. Vậy $a_1$ là $q_1$ nhân với một số.
- Bước 2 là $u_2 = a_2 - (q_1 \cdot a_2)\,q_1$, và bước 3 biến $u_2$ thành một số nhân với $q_2$. Vậy $a_2$ là $q_1$ nhân với một số, cộng $q_2$ nhân với một số.

Mỗi mũi tên trong hai mũi tên của bạn có một công thức pha trong khung. Các số của hai công thức pha ấy chính là những số mà các bước đã gặp trên đường đi.

## Một ma trận cho cả hai công thức pha

Đặt $a_1$ và $a_2$ vào các cột của một ma trận $A$, và $q_1$ và $q_2$ vào các cột của một ma trận $Q$. Trong *Where the Basis Lands*, một ma trận nhân với một vectơ là một tổ hợp các cột của ma trận. Vậy câu "mỗi cột của $A$ là một tổ hợp các cột của $Q$" viết được thành một tích:

$$
A = QT
$$

Hãy đọc nó theo từng cột: $Q$ nhân với cột thứ nhất của $T$ là $a_1$, và $Q$ nhân với cột thứ hai của $T$ là $a_2$. Vậy mỗi cột của $T$ chứa một công thức pha. $T$ có hai hàng và hai cột, và một trong bốn phần tử của nó bằng 0.

![$A$ của bạn, và $Q$ mà bạn đã tìm: hai cột đầu của phép quay của bạn. $T$ là phần bạn điền.](figure:factor_cells)

Gram–Schmidt tìm ra $Q$ và bỏ các số của $T$ đi. Giữ chúng lại chẳng tốn gì, và khi đó không mất gì về $A$: $Q$ nói khung chỉ về hướng nào, và $T$ nói hai mũi tên của bạn nằm thế nào trong khung đó.

## Một việc dùng đến $T$

Đây là một vectơ tạo từ hai mũi tên của bạn:

$$
b = {{ k3.recipe }} = {{ k3.b | tex }}
$$

![$a_1$, $a_2$ và $b$ của bạn. Mảng xám là một mẩu của mặt phẳng chứa $a_1$ và $a_2$; $b$ nằm trong đó.](figure:your_b)

$b$ nằm trong mặt phẳng của $a_1$ và $a_2$, và $q_1$, $q_2$ là một cơ sở trực chuẩn (orthonormal basis) của mặt phẳng đó. Vậy $b$ có toạ độ trong khung: hai số $y_1$ và $y_2$ với

$$
b = y_1\,q_1 + y_2\,q_2
$$

Có một đường dài và một đường ngắn tới hai số này. Cả hai cho cùng một $y$.

## Cần nộp

- $T$: hai hàng, mỗi hàng hai ô, từng phần tử như khi bạn viết trên giấy.
- $y$: $y_1$ ở ô trên, $y_2$ ở ô dưới.

Cả hai phải chính xác. Trước khi nộp $T$, hãy nhân thử: $QT$ phải cho lại đúng $A$ của bạn.
