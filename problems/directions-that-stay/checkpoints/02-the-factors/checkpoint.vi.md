---
title: Các hệ số
label_poly: "Các số $p$ và $q$ trong $\det(A - \lambda I) = \lambda^2 + p\,\lambda + q$, với $A = {{ A | tex }}$: $p$ ở ô trên, $q$ ở ô dưới"
label_lams: "Hai trị riêng của $A$, theo thứ tự nào cũng được"
---
Vectơ riêng (eigenvector) là một mũi tên $v$ khác vectơ không, có $Av = \lambda\,v$. Chuyển tất cả sang một vế: $Av - \lambda v = 0$. Vì $\lambda v$ cũng chính là $(\lambda I)\,v$, với $I$ là ma trận đơn vị, nên ta có

$$
(A - \lambda I)\,v = 0
$$

Ở đây $A - \lambda I$ là $A$ với hai phần tử trên đường chéo bị trừ đi $\lambda$. Ma trận này đưa một mũi tên khác vectơ không tới vectơ không. Vậy nó ép dẹt mặt phẳng, và một ma trận làm như thế đúng khi định thức (determinant) của nó bằng 0.

![Ánh xạ $E$ của hình mở đầu, với một số $\lambda$ thử được trừ khỏi đường chéo. Nét đứt: một chữ cái lúc đầu; tím: chữ cái đó sau khi qua $E - \lambda I$.](figure:pressed_flat)

Vậy các trị riêng (eigenvalue) của $A$ là các số $\lambda$ có $\det(A - \lambda I) = 0$. Với ma trận 2x2, định thức này là một đa thức bậc 2 theo $\lambda$, gọi là **đa thức đặc trưng (characteristic polynomial)** của $A$:

$$
\det(A - \lambda I) = \lambda^2 + p\,\lambda + q
$$

## Ma trận của bạn

Phép biến dạng (warp) của checkpoint 1:

$$
A = {{ A | tex }}
$$

## Nhiệm vụ

1. Tính $\det(A - \lambda I)$ và cho biết các số $p$ và $q$.
2. Cho biết hai trị riêng của $A$.

## Cần nộp

- $p$ ở ô trên và $q$ ở ô dưới.
- Hai trị riêng, theo thứ tự nào cũng được.

Cả bốn số đều là số nguyên và phải chính xác.

## Ghi chú

Một trong hai trị riêng là hệ số mà bạn đã tìm được ở checkpoint 1.
