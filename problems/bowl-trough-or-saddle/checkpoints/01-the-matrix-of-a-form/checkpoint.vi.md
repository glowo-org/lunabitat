---
title: Ma trận của một dạng toàn phương
label_M: "Ma trận đối xứng $M$ sao cho $E(d) = d^\top M\, d$, với $E(1, 0) = {{ E10 }}$, $E(0, 1) = {{ E01 }}$ và $E(1, 1) = {{ E11 }}$"
label_E: "Sai số $E(d)$ mà ma trận $M$ này cho tại phép dịch $d = ({{ d4 | join(', ') }})$"
---
Một hàm như $E(d) = d^\top M\, d$ được gọi là một **dạng toàn phương (quadratic form)**. Nó nhận một vectơ và cho ra một con số. *Points as Rows* đã tạo ra một con số như vậy từ hai điểm và một ma trận, $x'^\top F x$. Ở đây, hai bên là cùng một vectơ:

$$
E(d) = \begin{bmatrix} u & v \end{bmatrix} \begin{bmatrix} a & b \\ b & c \end{bmatrix} \begin{bmatrix} u \\ v \end{bmatrix}
$$

Ma trận của một dạng toàn phương luôn được chọn **đối xứng (symmetric)**: hai góc có cùng một số $b$. Khi đó mỗi dạng toàn phương có đúng một ma trận, và chỉ ba con số quyết định cả mặt cong: $a$, $b$ và $c$. Vì vậy, ba lần đo là đủ để tìm ra chúng.

## Các số đo của bạn

Một bộ theo dõi (tracker) đã dịch cửa sổ của nó ba lần, và lần nào cũng đo sai số khớp (matching error):

$$
E(1, 0) = {{ E10 }} \qquad E(0, 1) = {{ E01 }} \qquad E(1, 1) = {{ E11 }}
$$

![Mặt phẳng các phép dịch, với $v$ hướng xuống. Mỗi chấm đen là một phép dịch, kèm sai số đo được tại đó; ở gốc toạ độ, không dịch thì không có sai số. Chấm rỗng là phép dịch trong phần nhiệm vụ.](figure:measured)

## Nhiệm vụ

1. Tìm ma trận đối xứng $M$ của dạng toàn phương có ba giá trị này.
2. Dùng nó để dự đoán sai số tại một phép dịch chưa được đo: $d = ({{ d4 | join(', ') }})$.

## Cần nộp

- $M$: hai hàng, mỗi hàng hai ô.
- $E(d)$ tại $d = ({{ d4 | join(', ') }})$: một số.

Cả năm đều là số nguyên và phải chính xác.
