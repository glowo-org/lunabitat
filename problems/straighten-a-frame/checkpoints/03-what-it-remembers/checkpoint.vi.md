---
title: Phương pháp ghi nhớ điều gì
label_T: "Ma trận $T$ với $A = QT$, cho $A = {{ k2.A | tex }}$ và $Q = {{ k2.Q | tex }}$: hai hàng, mỗi hàng hai ô, từng phần tử như khi bạn viết trên giấy"
label_y: "Toạ độ $y$ của $b = {{ k3.recipe }} = {{ k3.b | tex }}$ trong khung $q_1$, $q_2$, sao cho $b = y_1\,q_1 + y_2\,q_2$: $y_1$ ở ô trên, $y_2$ ở ô dưới"
---
Gram–Schmidt đi từ $a_1$ và $a_2$ tới $q_1$ và $q_2$. Bây giờ hãy đi ngược lại: làm sao viết $a_1$ và $a_2$ theo $q_1$ và $q_2$?

Hãy đọc ngược các bước. Bước 1 cho biết $a_1$ là một số nhân với $q_1$. Bước 2 và bước 3 cho biết $a_2$ là một số nhân với $q_1$, cộng một số nhân với $q_2$.

## Một ma trận cho cả hai mũi tên

Đặt $a_1$ và $a_2$ vào các cột của ma trận $A$, đặt $q_1$ và $q_2$ vào các cột của ma trận $Q$. Khi đó một tích duy nhất viết được cả hai mũi tên:

$$
A = QT
$$

$Q$ nhân với cột thứ nhất của $T$ là $a_1$, và $Q$ nhân với cột thứ hai của $T$ là $a_2$. $T$ có hai hàng, hai cột, và một trong bốn phần tử của nó bằng 0.

![$A$ của bạn, và $Q$ mà bạn đã tìm ra: hai cột đầu của phép quay. $T$ là phần bạn phải điền.](figure:factor_cells)

## Một vectơ tạo từ hai mũi tên của bạn

$$
b = {{ k3.recipe }} = {{ k3.b | tex }}
$$

$b$ nằm trong mặt phẳng của $a_1$ và $a_2$, nên nó có toạ độ trong khung: hai số $y_1$ và $y_2$ sao cho

$$
b = y_1\,q_1 + y_2\,q_2
$$

Có một đường dài và một đường ngắn để tới hai số này. Cả hai cho cùng một $y$.

## Cần nộp

- $T$: hai hàng, mỗi hàng hai ô, từng phần tử như khi bạn viết trên giấy.
- $y$: $y_1$ ở ô trên, $y_2$ ở ô dưới.

Cả hai phải chính xác. Trước khi nộp $T$, hãy nhân thử: $QT$ phải cho lại đúng $A$ của bạn.

<!-- hints -->
Bước 2, đọc ngược: $a_2$ đã mất đi phần nào?

<!-- hint -->
Với $y$: $b$ được tạo từ $a_1$ và $a_2$. Còn hai mũi tên đó được tạo từ gì?
<!-- /hints -->
