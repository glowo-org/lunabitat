---
title: Các hướng
label_v_small: "Một vectơ riêng $v_1$ của $A = {{ A | tex }}$ ứng với trị riêng $\lambda_1 = {{ sh.l1 }}$: một mũi tên bất kỳ trên đường thẳng của nó, trừ vectơ không"
label_v_large: "Một vectơ riêng $v_2$ của $A$ ứng với trị riêng $\lambda_2 = {{ sh.l2 }}$: một mũi tên bất kỳ trên đường thẳng của nó, trừ vectơ không"
---
Mỗi trị riêng (eigenvalue) có một hướng của riêng nó. Với một trị riêng $\lambda$, các vectơ riêng (eigenvector) là các mũi tên $v$ khác vectơ không thoả

$$
(A - \lambda I)\,v = 0
$$

Đó là không gian null (null space) của ma trận $A - \lambda I$: tất cả những gì ma trận này đưa tới vectơ không. Định thức (determinant) của nó bằng 0, nên không gian null của nó không chỉ có vectơ không. Đó là cả một đường thẳng đi qua gốc toạ độ.

## Phép biến dạng của bạn

$$
A = {{ A | tex }} \qquad \lambda_1 = {{ sh.l1 }} \qquad \lambda_2 = {{ sh.l2 }}
$$

![Phép biến dạng (warp) của bạn trên giấy kẻ ô vuông: một chữ cái trước (nét đứt) và sau (tím). Giấy kẻ ô vuông không cho thấy những hướng nào được giữ nguyên.](figure:your_warp)

## Nhiệm vụ

1. Tìm một vectơ riêng $v_1$ ứng với trị riêng $\lambda_1 = {{ sh.l1 }}$.
2. Tìm một vectơ riêng $v_2$ ứng với trị riêng $\lambda_2 = {{ sh.l2 }}$.

## Cần nộp

Mỗi vectơ riêng hai phần tử, toạ độ thứ nhất ở ô trên.

Mọi mũi tên trên đúng đường thẳng đều được chấp nhận, trừ vectơ không: $(5, -1)$, $(-10, 2)$ và $(1, -\tfrac15)$ đều được coi là cùng một đáp án.

<!-- hints -->
Viết các hàng của $A - \lambda_1 I$ thành phương trình cho $v_1$?

<!-- hint -->
Phương trình thứ hai có nói thêm điều gì mới không?
<!-- /hints -->
