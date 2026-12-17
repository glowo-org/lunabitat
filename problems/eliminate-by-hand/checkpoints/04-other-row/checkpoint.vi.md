---
title: Hàng còn lại
label_L: "Ma trận $L$ với $M = LU$, các số 1 trên đường chéo và các số 0 phía trên, từng phần tử như khi bạn viết trên giấy"
label_z: "Nghiệm $z$ của $Lz = y'$ với $y' = {{ ys | tex }}$: phần tử đầu ở ô trên cùng"
label_def: "Hàng thứ hai của ánh xạ: $d$ ở ô trên cùng, $e$ ở giữa, $f$ ở dưới cùng"
---
Hệ phương trình cho hàng thứ hai của ánh xạ là

$$
M \begin{bmatrix} d \\ e \\ f \end{bmatrix} = y' \qquad M = {{ M | tex }} \qquad y' = {{ ys | tex }}
$$

Ở đây $y'$ liệt kê toạ độ $y$ của ba điểm rơi. Từ phép khử $M$ bạn đã có

$$
U = {{ show.U | tex }} \qquad \ell_{21} = {{ show.l21 }} \qquad \ell_{31} = {{ show.l31 }} \qquad \ell_{32} = {{ show.l32 }}
$$

Bạn có thể đưa $y'$ qua ba bước, như đã làm với $x'$. Nhưng trước hết hãy nhìn xem các hệ số nhân (multiplier) ghi lại điều gì. Nó thay đổi cách bạn nhìn phép khử.

## Đọc ngược phép khử

Theo dõi từng hàng của $M$ qua phép khử:

- Hàng 1 không hề đổi, nên nó là hàng 1 của $U$.
- Hàng 2 của $U$ là hàng 2 của $M$ trừ $\ell_{21}$ lần hàng 1.
- Hàng 3 của $U$ là hàng 3 của $M$ trừ $\ell_{31}$ lần hàng 1, rồi trừ $\ell_{32}$ lần hàng 2 mới, tức hàng 2 của $U$.

Giờ chuyển các hàng bị trừ sang vế bên kia:

$$
\begin{aligned} \text{hàng 1 của } M &= \text{hàng 1 của } U \\ \text{hàng 2 của } M &= \ell_{21} \cdot \text{hàng 1 của } U + \text{hàng 2 của } U \\ \text{hàng 3 của } M &= \ell_{31} \cdot \text{hàng 1 của } U + \ell_{32} \cdot \text{hàng 2 của } U + \text{hàng 3 của } U \end{aligned}
$$

Mỗi hàng của $M$ là một tổ hợp của các hàng của $U$, và tích của hai ma trận dựng các hàng của nó đúng theo cách này. Theo quy tắc của bài *Points as Rows*, phần tử của tích $LU$ ở hàng $i$, cột $j$ là hàng $i$ của $L$ nhân với cột $j$ của $U$. Trên cả một hàng, điều đó cộng các hàng của $U$ lại, với các phần tử của hàng $i$ của $L$ làm hệ số.

Vậy ba dòng trên là một tích, $M = LU$, và chúng cho bạn ma trận $L$ từng hàng một. Nó có các số 1 trên đường chéo và các số 0 phía trên: $L$ là **tam giác dưới (lower triangular)**. Đây là **phân tích LU (LU factorisation)** của $M$: phép khử viết $M$ thành tích của hai ma trận tam giác.

<!-- page -->

## Hai hệ tam giác

Viết $w$ cho cột gồm $d$, $e$ và $f$. Hệ $Mw = y'$ chính là $L\,(Uw) = y'$. Đặt tên cho phần trong ngoặc, $z = Uw$, và một hệ trở thành hai hệ, cả hai đều là tam giác:

1. $Lz = y'$. Ở đây phương trình *đầu tiên* mới là phương trình chỉ chứa một ẩn, nên bạn giải từ trên xuống: **thế xuôi (forward substitution)**.
2. $Uw = z$. Thế ngược (back substitution), như trước.

![Hình dạng của hai hệ: $L$ có các số ở đường chéo và phía dưới nó, $U$ ở đường chéo và phía trên nó. Thế xuôi bắt đầu ở hàng trên cùng, thế ngược ở hàng dưới cùng.](figure:two_solves)

Không hệ nào cần một phép khử mới.

## Nhiệm vụ

Viết ra $L$. Giải $Lz = y'$ để có $z$, rồi giải $Uw = z$ để có $w$.

## Cần nộp

- $L$, từng phần tử như khi bạn viết trên giấy: ba hàng, mỗi hàng ba ô.
- $z$, nghiệm của $Lz = y'$, phần tử đầu ở ô trên cùng.
- Hàng thứ hai của ánh xạ: $d$ ở ô trên cùng, $e$ ở giữa, $f$ ở dưới cùng.
