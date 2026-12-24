---
title: Hàng còn lại
label_L: "Ma trận $L$ với $M = LU$, có các số 1 trên đường chéo và các số 0 phía trên đường chéo, từng phần tử như khi bạn viết trên giấy"
label_z: "Nghiệm $z$ của $Lz = y'$ với $y' = {{ ys | tex }}$: phần tử đầu ở ô trên cùng"
label_def: "Hàng thứ hai của ánh xạ: $d$ ở ô trên cùng, $e$ ở giữa, $f$ ở dưới cùng"
---
Hệ phương trình cho hàng thứ hai của ánh xạ có vế phải là toạ độ $y$ của các điểm rơi:

$$
M \begin{bmatrix} d \\ e \\ f \end{bmatrix} = y' \qquad M = {{ M | tex }} \qquad y' = {{ ys | tex }}
$$

Ma trận vẫn như cũ, nên phép khử trên nó đã làm xong rồi:

$$
U = {{ show.U | tex }} \qquad \ell_{21} = {{ show.l21 }} \qquad \ell_{31} = {{ show.l31 }} \qquad \ell_{32} = {{ show.l32 }}
$$

## Đọc ngược phép khử

Hàng 2 của $U$ là hàng 2 của $M$ trừ đi $\ell_{21}$ lần hàng 1, và hàng 1 không hề đổi. Chuyển hàng bị trừ sang vế bên kia:

$$
\text{hàng 2 của } M = \ell_{21} \cdot \text{hàng 1 của } U + \text{hàng 2 của } U
$$

Hàng 3 đã bị đổi hai lần, nên hãy hoàn tác cả hai bước của nó theo cách này. Mỗi hàng của $M$ khi đó là một tổ hợp của các hàng của $U$. Tích của hai ma trận cũng tạo ra các hàng của nó như vậy: hàng $i$ của $LU$ là tổng các hàng của $U$, mỗi hàng nhân với một trọng số lấy từ hàng $i$ của $L$. Vậy có một ma trận $L$ sao cho

$$
M = LU
$$

Nó có các số 1 trên đường chéo và các số 0 phía trên đường chéo: đó là ma trận **tam giác dưới (lower triangular)**. Cách viết này gọi là **phân tích LU (LU factorisation)** của $M$.

## Hai hệ tam giác

Gọi $w$ là cột gồm $d$, $e$ và $f$. Hệ ${Mw = y'}$ chính là ${L\,(Uw) = y'}$. Đặt ${z = Uw}$ cho phần trong ngoặc, hệ này tách thành hai hệ, đều là hệ tam giác:

1. ${Lz = y'}$. Ở đây phương trình *đầu tiên* mới là phương trình chỉ chứa một ẩn, nên bạn giải từ trên xuống: **thế xuôi (forward substitution)**.
2. ${Uw = z}$. Thế ngược (back substitution), như trước.

![$L$ có các số ở đường chéo và phía dưới, $U$ có các số ở đường chéo và phía trên. Mũi tên chỉ thứ tự giải.](figure:two_solves)

## Cần nộp

- $L$, từng phần tử như khi bạn viết trên giấy.
- $z$, nghiệm của ${Lz = y'}$, phần tử đầu ở ô trên cùng.
- Hàng thứ hai của ánh xạ, tìm từ ${Uw = z}$: $d$ ở ô trên cùng, $e$ ở giữa, $f$ ở dưới cùng.

<!-- hints -->
Hàng 3 của $M$: mỗi hàng của $U$ góp bao nhiêu lần?

<!-- hint -->
Bước thứ hai trên hàng 3: trừ hàng 2 cũ, hay hàng 2 mới?
<!-- /hints -->
