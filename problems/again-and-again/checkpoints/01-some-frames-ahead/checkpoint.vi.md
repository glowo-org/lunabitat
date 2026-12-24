---
title: Vài khung hình sau
label_c: "Toạ độ $c$ của $x_0 = ({{ track.x0 | join(', ') }})$ trong cơ sở gồm các vectơ riêng của $F = {{ tr.F | tex }}$, mỗi vectơ riêng được nhân sao cho phần tử đầu của nó bằng 1: $c_1$, ứng với vectơ riêng của trị riêng lớn hơn, ở ô trên, và $c_2$ ở ô dưới"
label_xn: "Trạng thái $x_{ {{ tr.n }} } = F^{ {{ tr.n }} } x_0$: vị trí ở ô trên, vận tốc ở ô dưới; mỗi ô có thể là một biểu thức, chẳng hạn 5*(3/7)^4"
label_rest: "Trạng thái đứng yên, tức trạng thái mà $F^n x_0$ tiến lại càng lúc càng gần khi $n$ tăng: vị trí ở ô trên, vận tốc ở ô dưới"
---
Một bộ theo dõi (tracker) bám theo một vật di chuyển dọc theo một hàng của ảnh. Nó lưu **trạng thái (state)** của vật thành một cột gồm hai số: ở trên là vị trí $p$, tính bằng điểm ảnh, và ở dưới là vận tốc $w$, tính bằng điểm ảnh trên mỗi khung hình.

Khi bộ phát hiện (detector) mất dấu vật, bộ theo dõi cho vật **trôi theo quán tính (coast)**: nó dự đoán mỗi khung hình từ khung hình trước đó. Vị trí được cộng thêm vận tốc. Bộ theo dõi ngày càng ít tin vào vận tốc cũ: mỗi khung hình nhân vận tốc với một số $d$ nằm giữa 0 và 1:

$$
\begin{bmatrix} p \\ w \end{bmatrix} \ \longmapsto\ \begin{bmatrix} p + w \\ d\,w \end{bmatrix} = F \begin{bmatrix} p \\ w \end{bmatrix} \qquad F = \begin{bmatrix} 1 & 1 \\ 0 & d \end{bmatrix}
$$

Bộ lọc Kalman (Kalman filter) cũng dự đoán trạng thái của nó theo cách này.

## Bộ theo dõi của bạn

$$
F = {{ tr.F | tex }} \qquad x_0 = {{ track.x0 | tex }}
$$

Bộ phát hiện mất dấu vật ở khung hình 0, khi vật có trạng thái $x_0$: vật ở vị trí {{ tr.p0 }} và đang đi sang {{ "trái" if tr.left else "phải" }}, mỗi khung hình {{ tr.speed }} điểm ảnh.

![Hàng của ảnh, với vật ở khung hình 0 và chỗ mà bộ theo dõi đặt nó ở khung hình 1.](figure:first_frames)

Để có trạng thái ở khung hình {{ tr.n }}, bạn có thể áp dụng $F$ {{ tr.n }} lần. Trong cơ sở gồm các vectơ riêng (eigenvector) của $F$ có một cách ngắn hơn.

## Nhiệm vụ

1. Tìm các trị riêng (eigenvalue) và các vectơ riêng của $F$. Nhân mỗi vectơ riêng với một số sao cho phần tử đầu của nó bằng 1. Gọi vectơ riêng của trị riêng lớn hơn là $v_1$ và vectơ riêng còn lại là $v_2$. Sau đó tìm toạ độ $c$ của $x_0$ trong cơ sở này: $x_0 = c_1 v_1 + c_2 v_2$.
2. Tìm trạng thái $x_{ {{ tr.n }} } = F^{ {{ tr.n }} } x_0$ ở khung hình {{ tr.n }}.
3. Khi $n$ tăng, $F^n x_0$ tiến lại càng lúc càng gần một trạng thái: vật đứng yên. Hãy tìm trạng thái đó.

## Cần nộp

- $c$: $c_1$ ở ô trên, $c_2$ ở ô dưới.
- $x_{ {{ tr.n }} }$: vị trí ở ô trên, vận tốc ở ô dưới. Mỗi ô có thể là một biểu thức, chẳng hạn `5*(3/7)^4`.
- Trạng thái đứng yên: vị trí ở ô trên, vận tốc ở ô dưới.

Cả ba phải chính xác.

<!-- hints -->
$F$ làm gì với $v_1$? Còn với $v_2$?
<!-- /hints -->
