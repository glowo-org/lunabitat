---
title: Một điểm, từng bước một
label_mid: "Vị trí của điểm $X = ({{ chain.X | join(', ') }})$ sau khi phép dời hình thứ nhất trong hai phép đã tác động lên nó và trước khi phép kia tác động, khi {% if chain.stated4 == 'code' %}một chương trình tính `M = {{ chain.last4 }} @ {{ chain.first4 }}` rồi `M @ X`{% else %}điểm được đưa tới $MX$ với $M = {{ chain.last4 }}{{ chain.first4 }}${% endif %}, với $A = {{ chain.A | tex }}$ và $B = {{ chain.B | tex }}$: $x$, $y$, $z$ của nó từ trên xuống dưới, không có số 1"
label_end: "Vị trí của cùng điểm đó sau cả hai phép dời hình: $x$, $y$, $z$ của nó từ trên xuống dưới, không có số 1"
---
Đây lại là hai phép dời hình của checkpoint 3, và một điểm trong không gian để chúng dời:

$$
A = {{ chain.A | tex }} \qquad B = {{ chain.B | tex }} \qquad X = {{ chain.X | tex }}
$$

![Mỗi phép $A$ và $B$ làm gì với tấm thẻ, như ở checkpoint 3 (nét đứt: chỗ ban đầu).](figure:two_motions)

![Điểm $X$, với các đường dóng xuống mặt sàn và sang các trục.](figure:point_X)

{% if chain.stated4 == "code" -%}
Lần này một chương trình nhân hai ma trận trước, rồi áp tích lên điểm. `X` là điểm đó, viết thành một vectơ bốn phần tử kết thúc bằng số 1:

```python
M = {{ chain.last4 }} @ {{ chain.first4 }}
Y = M @ X
```

`@` là phép nhân của numpy giữa hai ma trận, và giữa một ma trận với một vectơ.
{%- else -%}
Lần này hai ma trận được nhân trước, và tích được áp lên điểm:

$$
Y = M X \qquad \text{với} \quad M = {{ chain.last4 }}{{ chain.first4 }}
$$

Ở đây $X$ và $Y$ có số 1 là phần tử thứ tư.
{%- endif %}

Ở đây điểm không bao giờ được lưu lại giữa hai phép dời hình. Dù vậy, chúng vẫn tác động lên nó lần lượt, và tích cho bạn biết phép nào tác động trước.

## Yêu cầu

1. Điểm ở đâu sau khi phép thứ nhất trong hai phép đã tác động lên nó, và trước khi phép kia tác động?
2. Nó ở đâu sau cả hai phép? Đó là {% if chain.stated4 == "code" %}giá trị mà `Y` chứa{% else %}$Y${% endif %}, bỏ số 1 đi.

## Cần nộp

Hai điểm trong không gian: vị trí sau riêng phép dời hình thứ nhất, và vị trí sau cả hai. Cho mỗi điểm với $x$, $y$ và $z$ từ trên xuống dưới. Đừng gõ số 1 của toạ độ thuần nhất.
