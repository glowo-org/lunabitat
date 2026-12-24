---
title: Một cặp, bốn con số
label_norm_q: "Độ dài $\lVert q \rVert$ của truy vấn"
label_norm_c: "Độ dài $\lVert c_1 \rVert$ của ứng viên"
label_dist: "Khoảng cách Euclid $\lVert q - c_1 \rVert$ giữa chúng"
label_cos: "Độ tương đồng cosin của $q$ và $c_1$"
---
Một chương trình so khớp so truy vấn $q$ với ứng viên đầu tiên $c_1$:

$$
q = ({{ q | join(", ") }}) \qquad c_1 = ({{ c1 | join(", ") }})
$$

{% if n == 3 %}
![$q$ và $c_1$ của bạn, vẽ thành mũi tên trong không gian: $x$ là phần tử thứ nhất, $y$ thứ hai, $z$ thứ ba. Từ mỗi đầu mũi tên, đường nét đứt đi thẳng tới mặt sàn, tức mặt phẳng $z = 0$, rồi từ đó về gốc toạ độ.](figure:your_pair)
{% else %}
![$q$ và $c_1$ của bạn, vẽ thành các cột, vì mũi tên có bốn phần tử thì không vẽ được: mỗi phần tử có một cặp cột. Cột nằm dưới đường kẻ là một phần tử âm.](figure:your_pair)
{% endif %}

## Đo bằng tích vô hướng

Để tính **tích vô hướng (dot product)** của hai vectơ, hãy nhân các phần tử theo từng cặp rồi cộng các tích lại:

$$
a \cdot b = a_1 b_1 + \dots + a_n b_n
$$

Độ dài, khoảng cách và góc đều được tính từ nó. Hãy nhìn $u = (8, 6)$ và $v = (1, 6)$:

![Hai độ dài được viết cạnh hai mũi tên, khoảng cách $7$ được viết cạnh đoạn nét đứt nối hai đầu mũi tên.](figure:example_pair)

**Độ dài (length)** của một vectơ là căn bậc hai của tích vô hướng của nó với chính nó:

$$
\lVert u \rVert = \sqrt{u \cdot u} = \sqrt{8^2 + 6^2} = 10 \qquad \lVert v \rVert = \sqrt{1^2 + 6^2} = \sqrt{37}
$$

**Khoảng cách Euclid (Euclidean distance)** là độ dài của hiệu hai vectơ:

$$
u - v = (7, 0) \qquad \lVert u - v \rVert = 7
$$

**Độ tương đồng cosin (cosine similarity)** là tích vô hướng chia cho cả hai độ dài. Nó là cosin của góc $\theta$ giữa hai mũi tên, góc này từ $0^\circ$ đến $180^\circ$:

$$
\cos\theta = \frac{u \cdot v}{\lVert u \rVert \, \lVert v \rVert} = \frac{8 \cdot 1 + 6 \cdot 6}{10 \sqrt{37}} = \frac{44}{10\sqrt{37}} \approx 0.72
$$

## Cần nộp

Bốn con số: độ dài $\lVert q \rVert$, độ dài $\lVert c_1 \rVert$, khoảng cách $\lVert q - c_1 \rVert$, và độ tương đồng cosin của $q$ và $c_1$. Mỗi số có một dạng chính xác với nhiều nhất một dấu căn.

Hãy giữ lại phần tính của bạn: checkpoint tiếp theo vẫn dùng hai vectơ này.
