---
title: Màu dọc theo các trục của chính nó
label_coords: "Toạ độ $c$ của điểm ảnh $x = ({{ colour.x | join(', ') }})$ theo các trục $q_1$, $q_2$, $q_3$ của bức ảnh của bạn: $c_1$ ở ô trên cùng, $c_3$ ở ô dưới cùng"
label_jitter: "Điểm ảnh $x = ({{ colour.x | join(', ') }})$ sau một bước ${{ three.alpha }}$ độ lệch chuẩn dọc theo $q_1$: đỏ ở ô trên, xanh lá ở ô giữa, xanh dương ở ô dưới"
---
Giờ hãy lấy cả ba con số của một điểm ảnh: đỏ, xanh lá và xanh dương, mỗi số từ 0 đến 255. Khi đó các điểm ảnh của một bức ảnh là một đám điểm trong không gian, với màu trung bình $\mu$ và một ma trận hiệp phương sai (covariance matrix) $C$ có ba hàng và ba cột.

## Bức ảnh của bạn

$$
\mu = {{ colour.mu | tex }} \qquad C = {{ colour.C | tex }}
$$

Mọi phần tử của $C$ đều dương: điểm ảnh nào có nhiều hơn ở một màu thì phần lớn cũng có nhiều hơn ở hai màu kia.

Một ma trận đối xứng (symmetric matrix) cỡ này có ba trị riêng (eigenvalue), và ba vectơ riêng (eigenvector) đơn vị vuông góc với nhau từng đôi một. Với $C$ của bạn, chúng là

$$
\lambda_1 = {{ colour.lams[0] }}, \ q_1 = {{ three.qcol[0] }} \qquad \lambda_2 = {{ colour.lams[1] }}, \ q_2 = {{ three.qcol[1] }} \qquad \lambda_3 = {{ colour.lams[2] }}, \ q_3 = {{ three.qcol[2] }}
$$

Đây là các hướng chính (principal direction) của các màu trong bức ảnh của bạn. Cả ba trục đều bắt đầu từ màu trung bình.

![Mỗi dải bắt đầu từ màu trung bình của bức ảnh của bạn, ở giữa, và đi về mỗi phía hai độ lệch chuẩn của đám điểm dọc theo một trục.](figure:colour_axes)

**Toạ độ.** Từ trung bình, đi dọc theo ba trục thì tới được mọi điểm ảnh $x$:

$$
x = \mu + c_1\, q_1 + c_2\, q_2 + c_3\, q_3
$$

Các số $c_1$, $c_2$, $c_3$ là **toạ độ** của điểm ảnh theo các trục của bức ảnh.

**Một bước dọc theo một trục.** Một mạng nơ-ron phải nhận ra một vật cả khi ánh sáng khác đi. Vì thế người ta huấn luyện nó trên những bức ảnh có màu đã bị đổi một chút. Một cách đổi trông tự nhiên là dời điểm ảnh dọc theo $q_1$, một đoạn bằng $\alpha$ lần độ lệch chuẩn (standard deviation) của đám điểm dọc theo $q_1$. Hai toạ độ còn lại của điểm ảnh giữ nguyên.{% if three.alpha_negative %} $\alpha$ âm nghĩa là đi ngược chiều $q_1$.{% endif %}

## Nhiệm vụ

1. Tìm toạ độ $c$ của điểm ảnh $x = ({{ colour.x | join(', ') }})$ theo các trục của bức ảnh của bạn.
2. Dời điểm ảnh này dọc theo $q_1$ một đoạn $\alpha = {{ three.alpha }}$ độ lệch chuẩn, và cho biết điểm ảnh mới theo đỏ, xanh lá và xanh dương.

## Cần nộp

- $c$: toạ độ $c_1$ ở ô trên cùng, rồi đến $c_2$ và $c_3$.
- Điểm ảnh mới: đỏ ở ô trên, xanh lá ở ô giữa, xanh dương ở ô dưới.

Với điểm ảnh của bạn, cả sáu con số đều là số nguyên.

<!-- hints -->
Với $c$: phần của $q_2$ dọc theo $q_1$ là bao nhiêu? Còn của $x - \mu$?

<!-- hint -->
Về bước dời: $\lambda_1$ là phương sai, hay độ lệch chuẩn?
<!-- /hints -->
