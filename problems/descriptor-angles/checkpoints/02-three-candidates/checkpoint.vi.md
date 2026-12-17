---
title: Ba ứng viên
label_angle: "Góc giữa $q$ và $c_1$, tính bằng độ"
label_c3_value: "{% if given == 'distance' %}Tích vô hướng $q \cdot c_3${% else %}Khoảng cách Euclid $\lVert q - c_3 \rVert${% endif %}"
label_near_dist: "Khoảng cách Euclid từ $q$ tới ứng viên gần nhất theo khoảng cách"
label_best_cos: "Độ tương đồng cosin của $q$ và ứng viên gần nhất theo cosin"
---
Chỉ mục (index) của bộ so khớp trả lời truy vấn $q = ({{ q | join(", ") }})$ bằng ba ứng viên:

- $c_1 = ({{ c1 | join(", ") }})$, ứng viên bạn đã đo;
- $c_2 = ({{ c2 | join(", ") }})$;
- $c_3$. Chỉ mục giữ kín các phần tử của nó. Chỉ mục chỉ báo hai con số về nó: độ dài $\lVert c_3 \rVert = {{ c3_norm }}$, và {% if given == "distance" %}khoảng cách tới truy vấn, $\lVert q - c_3 \rVert = {{ c3_dist }}${% else %}tích vô hướng với truy vấn, $q \cdot c_3 = {{ c3_dot }}${% endif %}.

{% if n == 3 %}
![$q$, $c_1$ và $c_2$ của bạn, vẽ thành mũi tên trong không gian ($x$, $y$, $z$: phần tử thứ nhất, thứ hai và thứ ba), mỗi đầu mũi tên được nối với mặt sàn bằng một đường nét đứt. Không có mũi tên nào cho $c_3$: bạn chỉ biết hai con số về nó.](figure:your_candidates)
{% else %}
![$q$, $c_1$ và $c_2$ của bạn, vẽ thành các cột, mỗi phần tử có ba cột. Không có cột nào cho $c_3$: bạn chỉ biết hai con số về nó.](figure:your_candidates)
{% endif %}

## Cần tìm

1. **Góc** $\theta$ giữa $q$ và $c_1$, tính bằng độ, với $0^\circ \le \theta \le 180^\circ$. Bạn đã tìm được cosin của nó ở checkpoint 1. Giờ hãy đi ngược từ cosin về góc.
2. {% if given == "distance" %}**Tích vô hướng** $q \cdot c_3$.{% else %}**Khoảng cách Euclid** $\lVert q - c_3 \rVert$.{% endif %} Hai con số mà chỉ mục báo là đủ. Hãy viết bình phương khoảng cách thành một tích vô hướng, $\lVert q - c_3 \rVert^2 = (q - c_3) \cdot (q - c_3)$, rồi khai triển nó ra.
3. **Ứng viên gần nhất theo khoảng cách**: $c_i$ có khoảng cách $\lVert q - c_i \rVert$ nhỏ nhất. Hãy cho biết khoảng cách đó.
4. **Ứng viên gần nhất theo cosin**: $c_i$ có độ tương đồng cosin với $q$ lớn nhất. Đó là ứng viên tạo với $q$ góc nhỏ nhất. Hãy cho biết độ tương đồng cosin đó.

## Cần nộp

Góc tính bằng độ (không phải radian), {% if given == "distance" %}tích vô hướng $q \cdot c_3${% else %}khoảng cách $\lVert q - c_3 \rVert${% endif %}, khoảng cách nhỏ nhất và độ tương đồng cosin lớn nhất, mỗi số ở dạng chính xác. Không có hai ứng viên nào bằng nhau, ở cả hai phép đo.
