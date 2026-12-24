---
title: Ba ứng viên
label_angle: "Góc giữa $q$ và $c_1$, tính bằng độ"
label_c3_value: "{% if given == 'distance' %}Tích vô hướng $q \cdot c_3${% else %}Khoảng cách Euclid $\lVert q - c_3 \rVert${% endif %}"
label_near_dist: "Khoảng cách Euclid từ $q$ tới ứng viên gần nhất theo khoảng cách"
label_best_cos: "Độ tương đồng cosin của $q$ và ứng viên gần nhất theo cosin"
---
Giờ chương trình so khớp có ba ứng viên cho truy vấn $q = ({{ q | join(", ") }})$:

- $c_1 = ({{ c1 | join(", ") }})$, ứng viên bạn đã đo;
- $c_2 = ({{ c2 | join(", ") }})$;
- $c_3$, với các phần tử bị giấu đi. Bạn chỉ biết độ dài của nó, ${\lVert c_3 \rVert = {{ c3_norm }} }$, và {% if given == "distance" %}khoảng cách từ nó tới truy vấn, ${\lVert q - c_3 \rVert = {{ c3_dist }} }${% else %}tích vô hướng của nó với truy vấn, ${q \cdot c_3 = {{ c3_dot }} }${% endif %}.

{% if n == 3 %}
![$q$, $c_1$ và $c_2$ của bạn, vẽ thành mũi tên trong không gian, mỗi đầu mũi tên được nối với mặt sàn bằng một đường nét đứt. $c_3$ không được vẽ.](figure:your_candidates)
{% else %}
![$q$, $c_1$ và $c_2$ của bạn, vẽ thành các cột, mỗi phần tử có ba cột. $c_3$ không được vẽ.](figure:your_candidates)
{% endif %}

Ứng viên gần nhất **theo khoảng cách** là ứng viên có khoảng cách tới $q$ nhỏ nhất. Ứng viên gần nhất **theo cosin** là ứng viên có độ tương đồng cosin với $q$ lớn nhất, tức là góc nhỏ nhất. Dù đo theo cách nào, cũng không có hai ứng viên nào bằng nhau.

## Cần nộp

1. Góc giữa $q$ và $c_1$, tính bằng độ, từ $0^\circ$ đến $180^\circ$, không bao giờ âm.
2. {% if given == "distance" %}Tích vô hướng $q \cdot c_3$.{% else %}Khoảng cách $\lVert q - c_3 \rVert$.{% endif %}
3. Khoảng cách từ $q$ tới ứng viên gần nhất theo khoảng cách.
4. Độ tương đồng cosin của $q$ và ứng viên gần nhất theo cosin.

Mỗi số đều có một dạng chính xác.

## Ghi chú

Với $c_3$, hãy viết bình phương khoảng cách thành một tích vô hướng, ${\lVert q - c_3 \rVert^2 = (q - c_3) \cdot (q - c_3)}$, rồi khai triển nó.
