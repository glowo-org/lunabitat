---
title: Hướng thứ ba, không mất công
label_q3: "Một vectơ riêng $q_3$ ứng với trị riêng thứ ba của $T = {{ T | tex }}$: các phần tử theo $x$, $y$ và $t$ từ trên xuống dưới, độ dài nào cũng được"
label_lams: "Các trị riêng $\lambda_1$, $\lambda_2$, $\lambda_3$ của $T$ ứng với $q_1$, $q_2$, $q_3$, theo thứ tự này từ trên xuống dưới"
label_flow: "Luồng $(u, v)$, sao cho $(u, v, 1)$ là một bội của $q_3$: $u$ ở ô trên"
---
Video cho mỗi điểm ảnh thêm một con số thứ ba: $I_t$ cho biết điểm ảnh sáng hơn bao nhiêu so với khung hình trước. Đặt $(I_x, I_y, I_t)$ của mỗi điểm ảnh trong cửa sổ vào một hàng của bảng $G$. Khi đó $T = G^\top G$ là một ma trận đối xứng (symmetric) có ba hàng, tức tensor cấu trúc (structure tensor) của một cửa sổ được theo dõi qua vài khung hình. Đây là tensor của một cửa sổ như vậy:

$$
T = {{ T | tex }}
$$

$T$ có ba trị riêng (eigenvalue) **khác nhau**, mỗi trị riêng có một hướng trong không gian $(x, y, t)$. Hai trong ba hướng đó đã được tính sẵn cho bạn, dưới dạng vectơ riêng (eigenvector) đơn vị:

$$
q_1 = {{ q1v_tex }} \qquad\qquad q_2 = {{ q2v_tex }}
$$

![$q_1$ (xanh dương) và $q_2$ (cam) của bạn trong không gian $(x, y, t)$. Hai hình vuông là cửa sổ ở một khung hình và ở khung hình tiếp theo: bạn nhìn bức ảnh từ phía trước, và thời gian đi ra xa bạn.](figure:two_of_three)

Dọc theo hướng thứ ba, $q_3$, độ sáng của cửa sổ thay đổi ít nhất, và bộ theo dõi (tracker) coi đó là hướng cửa sổ chuyển động. Hãy nhân $q_3$ với một số sao cho phần tử cuối của nó bằng 1. Khi đó hai phần tử đầu là **luồng (flow)** của cửa sổ: nó dời đi bao xa trong một khung hình, $u$ điểm ảnh sang phải và $v$ điểm ảnh xuống dưới.

$$
q_3 \ \text{ là một bội của } \ \begin{bmatrix} u \\ v \\ 1 \end{bmatrix}
$$

## Cần nộp

- $q_3$: một vectơ riêng ứng với trị riêng thứ ba, với các phần tử theo $x$, $y$ và $t$ từ trên xuống dưới. Độ dài nào và dấu nào cũng được chấp nhận.
- $\lambda_1$, $\lambda_2$, $\lambda_3$: các trị riêng ứng với $q_1$, $q_2$ và $q_3$, theo thứ tự này từ trên xuống dưới.
- Luồng $(u, v)$, với $u$ ở ô trên. Đáp án là số chính xác: gõ phân số như `7/3`.

<!-- hints -->
$q_3$ hợp với $q_1$ và $q_2$ góc bao nhiêu độ?

<!-- hint -->
Còn $\lambda_1$: $T$ làm gì với $q_1$?
<!-- /hints -->
