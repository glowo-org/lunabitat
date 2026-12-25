---
title: Không cần tìm vectơ riêng trước
label_x3: "$x_3 = M^3 x_0$ với $M = {{ pw.M | tex }}$ và $x_0 = ({{ power.x0 | join(', ') }})$, hoặc một bội bất kỳ của nó: điểm ảnh 1 ở ô trên, điểm ảnh 2 ở ô dưới"
label_rq: "Thương Rayleigh $\dfrac{x_3 \cdot M x_3}{x_3 \cdot x_3}$ của vectơ đó: một số; có thể gõ một biểu thức, chẳng hạn (3*13 + 1*4)/(3^2 + 1^2)"
---
Cho tới giờ, bạn tìm các vectơ riêng (eigenvector) trước, rồi nhờ chúng mà có các luỹ thừa. Với ma trận hai hàng thì dễ. Nhưng một bộ lọc (filter) trên cả bức ảnh là một ma trận có hàng triệu hàng: không ai giải $\det(A - \lambda I) = 0$ cho nó, còn nhân với nó một lần thì lại rẻ. Vậy hãy đi theo chiều ngược lại: nhân vài lần, rồi đọc ra một vectơ riêng và trị riêng (eigenvalue) của nó từ kết quả.

## Một bộ lọc không làm mờ

Hãy lấy hai điểm ảnh, và một bộ lọc có các trọng số không có tổng bằng 1:

$$
M = {{ pw.M | tex }}
$$

Các trọng số ở đây lớn hơn trong bộ lọc thật, để bạn được tính với số nguyên, và điểm ảnh có thể âm.

Một lượt (pass) biến các điểm ảnh $(u, v)$ thành $({{ pw.row1 }},\ {{ pw.row2 }})$. Ở đây không có gì đứng yên: các con số lớn lên sau mỗi lượt. Cái ổn định dần là **hoa văn (pattern)**, tức tỉ số giữa hai điểm ảnh. Hãy bắt đầu từ

$$
x_0 = {{ power.x0 | tex }}
$$

![Vectơ ban đầu $x_0$ và các điểm ảnh sau một lượt, $M x_0$, vẽ thành mũi tên: điểm ảnh 1 ($u$) tính sang phải và điểm ảnh 2 ($v$) tính lên trên.](figure:first_pass)

## Thương Rayleigh

Sau ba lượt, hoa văn đã gần như ổn định, nên $x_3$ gần với một vectơ riêng. Làm sao đọc ra trị riêng của nó? Với một vectơ riêng, cả hai phần tử của $Mx$ đều bằng $\lambda$ lần phần tử tương ứng của $x$. Với một vectơ chỉ gần đúng, hai phần tử cho ra hai số khác nhau. **Thương Rayleigh (Rayleigh quotient)** gộp chúng thành một số:

$$
r(x) = \frac{x \cdot Mx}{x \cdot x}
$$

Nếu $x$ là một vectơ riêng thì $Mx = \lambda x$, và $r(x)$ bằng đúng $\lambda$. Ví dụ, với ma trận $\begin{bmatrix} 4 & 1 \\ 1 & 1 \end{bmatrix}$ và $x = (3, 1)$, bạn được $Mx = (13, 4)$ và

$$
r(x) = \frac{3 \cdot 13 + 1 \cdot 4}{3^2 + 1^2} = \frac{43}{10}
$$

## Nhiệm vụ

1. Áp dụng bộ lọc của bạn ba lần: tìm $x_3 = M^3 x_0$.
2. Tìm thương Rayleigh $r(x_3)$, với $M$ của bạn.

## Cần nộp

- $x_3$: điểm ảnh 1 ở ô trên, điểm ảnh 2 ở ô dưới. Chỉ hướng của nó là quan trọng, nên bội nào của nó cũng được chấp nhận. Bất cứ khi nào hai số có thừa số chung, bạn có thể chia cả hai cho thừa số đó.
- $r(x_3)$: một số. Bạn có thể để biểu mẫu tính hộ: `(3*13 + 1*4)/(3^2 + 1^2)`.

Thương phải chính xác. Trị riêng thật thì gần với nó, nhưng không được chấp nhận.
