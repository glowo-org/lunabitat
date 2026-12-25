---
title: "Làm trắng: một màu cách cụm bao xa?"
label_W: "Ma trận làm trắng đối xứng $W = C^{-1/2}$ của cụm có $C = {{ sh.C }}$, không làm xoay gì cả. Phân số thì gõ nguyên dạng, chẳng hạn `47/5`"
label_m2: "Bình phương khoảng cách Mahalanobis tính từ cụm: $d_M(g)^2$ với $g = ({{ g | join(', ') }})$ ở ô trên, $d_M(h)^2$ với $h = ({{ h | join(', ') }})$ ở ô dưới"
---
Vẫn cụm đó, một lần nữa:

$$
\mu = {{ sh.mean }} \qquad C = {{ sh.C }}
$$

Một khung hình mới tới, và bộ theo dõi (tracker) phải cho biết những điểm ảnh nào của nó là của vật. Hai trong số các điểm ảnh đó có sắc độ (chroma)

$$
g = {{ g | tex }} \qquad h = {{ h | tex }}
$$

![Các mẫu của bạn cùng trung bình $\mu$ của chúng, và hai điểm ảnh của khung hình mới (hai hình vuông).](figure:two_pixels)

**Làm trắng (whitening)** là dời mọi màu $p$ tới $z = W(p - \mu)$, sao cho các mẫu (sample) có phương sai (variance) bằng 1 dọc theo mọi hướng. $W$ của bạn là **ma trận làm trắng (whitening matrix) đối xứng** $C^{-1/2}$. Nó không làm xoay gì cả: một bước dọc theo một hướng chính (principal direction) của cụm giữ nguyên hướng, chỉ độ dài của nó thay đổi.

**Hình elip của cụm** nằm quanh $\mu$. Hai bán trục (half-axis) của nó nằm dọc theo hướng có phương sai lớn nhất và hướng có phương sai nhỏ nhất, và mỗi bán trục dài bằng một độ lệch chuẩn (standard deviation). Hãy cho cả hai bán trục dài ra theo cùng một hệ số tới khi hình elip đi qua một màu $p$. Hệ số này là **khoảng cách Mahalanobis (Mahalanobis distance)** $d_M(p)$ từ cụm tới $p$.

## Cần nộp

- $W$: hai hàng, mỗi hàng hai ô. Phân số thì gõ nguyên dạng.
- Bình phương của hai khoảng cách: $d_M(g)^2$ ở ô trên và $d_M(h)^2$ ở ô dưới.
