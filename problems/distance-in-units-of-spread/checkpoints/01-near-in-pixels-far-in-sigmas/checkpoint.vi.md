---
title: Gần theo điểm ảnh, xa theo sigma
label_e2: "Bình phương khoảng cách thường tính từ $\mu = ({{ mu | join(', ') }})$: $\lVert a - \mu \rVert^2$ với $a = ({{ a | join(', ') }})$ ở ô trên, $\lVert b - \mu \rVert^2$ với $b = ({{ b | join(', ') }})$ ở ô dưới"
label_m2: "Bình phương khoảng cách Mahalanobis tính từ đám điểm có $C = {{ C | tex }}$: $d_M(a)^2$ ở ô trên, $d_M(b)^2$ ở ô dưới"
---
Đây là lần theo dõi của bạn. Bộ theo dõi (tracker) dự đoán người đó ở $\mu$, và đám điểm gồm những vị trí mà người đó có thể ở có ma trận hiệp phương sai (covariance matrix) $C$. Bộ phát hiện (detector) tìm thấy hai người, ở $a$ và ở $b$. Mỗi vị trí tìm thấy như vậy gọi là một **phát hiện (detection)**.

$$
\mu = {{ mu | tex }} \qquad C = {{ C | tex }} \qquad a = {{ a | tex }} \qquad b = {{ b | tex }}
$$

![Vị trí dự đoán $\mu$ của bạn cùng hình elip của đám điểm (xanh lá), và hai phát hiện.](figure:track)

**Theo điểm ảnh.** Khoảng cách thường (plain distance) từ $\mu$ tới một vị trí $p$ là độ dài $\lVert p - \mu \rVert$.

**Theo đơn vị của đám điểm.** *The Shape of a Cloud* đã tìm ra hình elip của một đám điểm: một vị trí $p$ nằm trên nó khi

$$
(p - \mu)^\top C^{-1} (p - \mu) = 1
$$

Hãy cho hình elip này lớn dần quanh $\mu$ tới khi nó đi qua $p$. Nó giữ nguyên hình dạng: cả hai bán trục (half-axis) dài ra theo cùng một hệ số. Hệ số này là **khoảng cách Mahalanobis (Mahalanobis distance)** $d_M(p)$ từ đám điểm tới $p$. Nó bằng 1 ngay trên hình elip, và bằng 2 trên hình elip có hai bán trục dài gấp đôi. Bên trong hình elip, nó nhỏ hơn 1.

Dọc theo hai trục của nó, hình elip vươn ra đúng một độ lệch chuẩn (standard deviation) của đám điểm. Vì vậy người ta đếm khoảng cách này bằng số độ lệch chuẩn, gọi là **sigma**, theo tên chữ $\sigma$: "$p$ cách 2 sigma" nghĩa là $d_M(p) = 2$.

Ví dụ, lấy $\mu = (0, 0)$ và $C = \begin{bmatrix} 16 & 0 \\ 0 & 1 \end{bmatrix}$. Hình elip vươn ra 4 dọc theo $x$ và 1 dọc theo $y$. Hai bán trục của nó phải dài gấp đôi thì mới tới được $(8, 0)$, nên vị trí đó cách 2 sigma. Vị trí $(0, 3)$ gần hơn nhiều nếu tính theo điểm ảnh, mà lại cách 3 sigma.

## Nhiệm vụ

Với mỗi phát hiện trong hai phát hiện của bạn, tìm bình phương khoảng cách thường từ $\mu$ tới nó, và bình phương khoảng cách Mahalanobis từ đám điểm tới nó.

## Cần nộp

- Bình phương hai khoảng cách thường: của $a$ ở ô trên, của $b$ ở ô dưới. Cả hai đều là số nguyên.
- Bình phương hai khoảng cách Mahalanobis, theo cùng thứ tự. Gõ phân số như `47/12`. Bạn không cần rút gọn.

Đề hỏi bình phương để không đáp án nào có căn bậc hai.

<!-- hints -->
Tại $(8, 0)$ trong ví dụ, vế trái phương trình hình elip bằng mấy?

<!-- hint -->
Lấy $p$ trên hình elip rồi gấp đôi $p - \mu$. Vế trái thành mấy?
<!-- /hints -->
