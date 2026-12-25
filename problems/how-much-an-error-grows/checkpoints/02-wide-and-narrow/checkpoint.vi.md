---
title: Rộng và hẹp
label_k_wide: "$\kappa$ của cặp rộng, máy ảnh 1 và 2: $A_{\text{wide}} = {{ k2.wide.A | tex }}$"
label_k_narrow: "$\kappa$ của cặp hẹp, máy ảnh 1 và 3: $A_{\text{narrow}} = {{ k2.narrow.A | tex }}$"
label_move: "Điểm của cặp hẹp dời đi bao xa khi máy ảnh 3 đọc dư ${{ k2.eps }}$ và máy ảnh 1 đọc chính xác: độ dài của $\delta X$"
---
Ba máy ảnh nhìn một điểm từ trên xuống. Cả ba có độ phóng (zoom) bằng 1: mỗi hàng là một vectơ đơn vị (unit vector).

$$
a_1 = {{ k2.a[0] }} \qquad a_2 = {{ k2.a[1] }} \qquad a_3 = {{ k2.a[2] }}
$$

![Ba máy ảnh của bạn, với các đường ngắm (line of sight) đi qua điểm: máy ảnh 1 xanh dương, máy ảnh 2 cam, máy ảnh 3 xanh mòng két.](figure:three_units)

Hai máy ảnh là đủ để tìm ra điểm. Hãy lấy máy ảnh 1 và 2, **cặp rộng**: hai đường ngắm của chúng cắt nhau theo góc khoảng ${{ k2.wide.angle }}°$. Hoặc lấy máy ảnh 1 và 3, **cặp hẹp**: hai đường ngắm của chúng cắt nhau theo góc chỉ khoảng ${{ k2.narrow.angle }}°$. Mỗi cặp có ma trận của nó, mỗi hàng là một máy ảnh:

$$
A_{\text{wide}} = {{ k2.wide.A | tex }} \qquad A_{\text{narrow}} = {{ k2.narrow.A | tex }}
$$

Ở đây không máy ảnh nào có độ phóng lớn hơn máy khác. Vì vậy, hai số điều kiện (condition number) khác nhau bao nhiêu cũng chỉ là do hướng nhìn.

Rồi một số đọc (reading) bị sai: máy ảnh 3 đọc dư ${{ k2.eps }}$, còn máy ảnh 1 đọc chính xác. Vì vậy điểm bạn tính từ cặp hẹp dời đi.

## Cần nộp

- $\kappa(A_{\text{wide}})$.
- $\kappa(A_{\text{narrow}})$.
- Điểm của cặp hẹp dời đi bao xa: độ dài của $\delta X$ với sai số $\delta b = (0,\ {{ k2.eps }})$.

Mỗi đáp án là một số nguyên, một phân số hoặc một số thập phân, và phải chính xác. Hai góc ở trên đã được làm tròn: đừng dùng chúng để tính.

<!-- hints -->
Với hai số $\kappa$: các hàng có độ dài 1. Tích nào dùng được điều đó?

<!-- hint -->
$A$ và $A^\top$ có cùng các trị kỳ dị.
<!-- /hints -->
