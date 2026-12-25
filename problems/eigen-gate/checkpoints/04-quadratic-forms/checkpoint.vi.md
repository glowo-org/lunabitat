---
title: "Dạng toàn phương: sai số của một phép dịch"
label_N: "Ma trận đối xứng $N$ sao cho $E(d) = d^\top N\, d$, với $E(1, 0) = {{ E10 }}$, $E(0, 1) = {{ E01 }}$ và $E(1, 1) = {{ E11 }}$"
label_Emin: "Sai số nhỏ nhất $E(d)$ trong mọi phép dịch $d$ có độ dài 1"
label_half: "Hai bán trục của hình elip $E(d) = {{ k }}$: bán trục dài ở ô trên, bán trục ngắn ở ô dưới. Gõ căn bậc hai như `sqrt(11)`"
---
Nhiều khung hình sau đó, mảnh ảnh (patch) trông đã khác, nên tensor cấu trúc (structure tensor) của nó là một ma trận mới, $N$. Bộ theo dõi (tracker) lại đi tìm mảnh ảnh, bằng cách thử các phép dịch (shift). Phép dịch $d = (u, v)$ dời mảnh ảnh $u$ điểm ảnh sang phải và $v$ điểm ảnh xuống dưới, và **sai số khớp (matching error)** $E(d)$ cho biết mảnh ảnh sau khi dịch khớp tệ đến mức nào. Với các phép dịch nhỏ, nó là một dạng toàn phương (quadratic form) có ma trận đối xứng (symmetric matrix) $N$:

$$
E(d) = d^\top N\, d
$$

Bộ theo dõi đã đo ba phép dịch:

$$
E(1, 0) = {{ E10 }} \qquad E(0, 1) = {{ E01 }} \qquad E(1, 1) = {{ E11 }}
$$

![Mặt phẳng các phép dịch, với $v$ hướng xuống. Mỗi chấm là một phép dịch, kèm sai số tại đó.](figure:three_shifts)

## Cần nộp

- Ma trận $N$: hai hàng, mỗi hàng hai ô.
- Sai số nhỏ nhất $E(d)$ trong mọi phép dịch $d$ có độ dài 1.
- Hai **bán trục (half-axis)** của hình elip $E(d) = {{ k }}$, tức khoảng cách từ gốc toạ độ tới điểm xa nhất và tới điểm gần nhất của nó: bán trục dài ở ô trên, bán trục ngắn ở ô dưới. Căn bậc hai thì cứ gõ nguyên dạng, chẳng hạn `sqrt(11)`.
