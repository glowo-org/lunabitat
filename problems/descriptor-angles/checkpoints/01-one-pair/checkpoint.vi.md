---
title: Một cặp, bốn con số
label_norm_q: "Độ dài $\lVert q \rVert$ của truy vấn"
label_norm_c: "Độ dài $\lVert c_1 \rVert$ của ứng viên"
label_dist: "Khoảng cách Euclid $\lVert q - c_1 \rVert$ giữa chúng"
label_cos: "Độ tương đồng cosin của $q$ và $c_1$"
---
Một bộ so khớp (matcher) đang giữ một bộ mô tả truy vấn (query descriptor) $q$, và ứng viên (candidate) đầu tiên $c_1$ mà nó muốn so với $q$:

$$
q = ({{ q | join(", ") }}) \qquad c_1 = ({{ c1 | join(", ") }})
$$

{% if n == 3 %}
![$q$ và $c_1$ của bạn, vẽ thành mũi tên trong không gian: $x$ là phần tử thứ nhất, $y$ là phần tử thứ hai, $z$ là phần tử thứ ba. Một đường nét đứt nối mỗi đầu mũi tên với mặt sàn; cái bóng nét đứt trên sàn chạy từ gốc toạ độ tới điểm nằm ngay dưới đầu mũi tên.](figure:your_pair)
{% else %}
![$q$ và $c_1$ của bạn, vẽ thành các cột, mỗi phần tử trong bốn phần tử có một cặp cột. Cột nằm dưới đường kẻ là một phần tử âm.](figure:your_pair)
{% endif %}

Việc của bạn là đo cặp này bằng bốn con số: hai độ dài, một khoảng cách và một độ tương đồng cosin.

## Bốn con số trên một ví dụ nhỏ

Đây là hai mũi tên trong mặt phẳng, $u = (8, 6)$ và $v = (1, 6)$:

![Hai độ dài được viết cạnh các mũi tên, khoảng cách $7$ được viết cạnh khoảng hở nét đứt giữa hai đầu mũi tên, và $\theta$ đánh dấu góc giữa hai mũi tên.](figure:example_pair)

**Độ dài.** Độ dài (length, hay chuẩn, norm) của $u$ là mũi tên của nó dài bao nhiêu. Bình phương các phần tử, cộng lại, rồi lấy căn bậc hai. Đây chính là định lý Pythagoras:

$$
\lVert u \rVert = \sqrt{u \cdot u} = \sqrt{8^2 + 6^2} = 10 \qquad \lVert v \rVert = \sqrt{1^2 + 6^2} = \sqrt{37}
$$

**Khoảng cách.** Khoảng cách (distance) là khoảng hở giữa hai đầu mũi tên. Trừ từng phần tử một, rồi lấy độ dài của phần còn lại:

$$
u - v = (7, 0) \qquad \lVert u - v \rVert = 7
$$

**Độ tương đồng cosin.** Đại lượng này (cosine similarity) chỉ nhìn vào hướng. Lấy tích vô hướng (dot product), rồi chia cho cả hai độ dài:

$$
\frac{u \cdot v}{\lVert u \rVert \, \lVert v \rVert} = \frac{8 \cdot 1 + 6 \cdot 6}{10 \sqrt{37}} = \frac{44}{10\sqrt{37}} \approx 0.72
$$

Nó là cosin của góc $\theta$, nên nó nằm giữa $-1$ và $1$: bằng $1$ khi hai mũi tên chỉ cùng một hướng, bằng $0$ khi chúng vuông góc, và bằng $-1$ khi chúng chỉ hai hướng ngược nhau. Nó không có đơn vị.

Với {{ n }} phần tử, không có gì thay đổi: mỗi tổng chỉ có {{ n }} số hạng thay vì 2.{% if n == 4 %} Trên các cột của bạn, tích vô hướng nhân hai cột của từng phần tử với nhau rồi cộng bốn tích lại.{% endif %}

## Cần nộp

Bốn con số, theo thứ tự này: độ dài $\lVert q \rVert$, độ dài $\lVert c_1 \rVert$, khoảng cách $\lVert q - c_1 \rVert$, và độ tương đồng cosin của $q$ và $c_1$. Mỗi số có một dạng chính xác chứa nhiều nhất một dấu căn.

Hãy giữ lại phần tính toán của bạn ($q \cdot q$, $q \cdot c_1$ và các số còn lại): checkpoint tiếp theo tiếp tục với chính hai vectơ này.
