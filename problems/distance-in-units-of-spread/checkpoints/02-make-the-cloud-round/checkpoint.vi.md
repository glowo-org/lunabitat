---
title: Làm cho đám điểm tròn
label_W: "Ma trận làm trắng $W = C^{-1/2}$ của đám điểm có $C = {{ C | tex }}$: ma trận đối xứng, không làm xoay gì cả"
label_za: "Phát hiện $a = ({{ a | join(', ') }})$ của bạn sau khi làm trắng: $z_a = W(a - \mu)$ với $\mu = ({{ mu | join(', ') }})$"
label_zb: "Phát hiện $b = ({{ b | join(', ') }})$ của bạn sau khi làm trắng: $z_b = W(b - \mu)$"
---
Trong ảnh, đám điểm của bạn dài theo chiều này và hẹp theo chiều kia, nên dùng thước thường ở đó thì không công bằng. Vậy hãy thay đổi bức hình và giữ cái thước thường: dời mọi vị trí sao cho đám điểm trở nên tròn, với độ lệch chuẩn (standard deviation) bằng 1 theo mọi hướng. Việc này gọi là **làm trắng (whitening)** đám điểm.

![Sáu mươi trong số những vị trí mà người đó có thể ở, cùng hình elip của đám điểm của bạn (xanh lá) và hai phát hiện của bạn.](figure:cloud)

Một ma trận làm được việc đó, gọi là **ma trận làm trắng (whitening matrix)** $W$. Một vị trí $p$ của ảnh được dời tới

$$
z = W(p - \mu)
$$

Ma trận $W$ của bạn không làm xoay gì cả: một bước dọc theo một trục của đám điểm giữ nguyên hướng, chỉ độ dài của nó thay đổi. Chỉ có một ma trận như vậy. Nó đối xứng (symmetric), và được viết là

$$
W = C^{-1/2}
$$

Với đám điểm trong ví dụ ở checkpoint 1, $C = \begin{bmatrix} 16 & 0 \\ 0 & 1 \end{bmatrix}$, các trục của đám điểm chính là các trục của ảnh, và $W = \begin{bmatrix} 1/4 & 0 \\ 0 & 1 \end{bmatrix}$. Nó làm mọi bước dọc theo $x$ ngắn đi bốn lần và giữ nguyên $y$. Đám điểm của bạn nằm nghiêng, nên $W$ của bạn không có số 0 nào.

## Số liệu của bạn

$$
\mu = {{ mu | tex }} \qquad C = {{ C | tex }} \qquad a = {{ a | tex }} \qquad b = {{ b | tex }}
$$

## Nhiệm vụ

1. Tìm $W$ cho đám điểm của bạn.
2. Làm trắng hai phát hiện (detection) của bạn: $z_a = W(a - \mu)$ và $z_b = W(b - \mu)$.

Trước khi nộp, hãy tính bình phương độ dài của $z_a$ và $z_b$. Bạn đã gặp hai con số này chưa?

## Cần nộp

- $W$: hai hàng, mỗi hàng hai ô. Các phần tử của nó là phân số; gõ như `5/3`.
- $z_a$ và $z_b$: phần tử thứ nhất ở ô trên, phần tử thứ hai ở ô dưới.

<!-- hints -->
Dọc theo mỗi trục của đám điểm, một sigma dài mấy điểm ảnh?

<!-- hint -->
$W$ gồm hai lớp nào, như trong *Two Stretches at Right Angles*?
<!-- /hints -->
