---
title: Một điểm, từng bước một
label_mid: "Vị trí của điểm $X = ({{ chain.X | join(', ') }})$ sau khi phép dời hình thứ nhất trong hai phép đã tác động lên nó và trước khi phép kia tác động, khi {% if chain.stated4 == 'code' %}một chương trình tính `M = {{ chain.last4 }} @ {{ chain.first4 }}` rồi `M @ X`{% else %}điểm được đưa tới $MX$ với $M = {{ chain.last4 }}{{ chain.first4 }}${% endif %}, với $A = {{ chain.A | tex }}$ và $B = {{ chain.B | tex }}$: $x$, $y$, $z$ của nó từ trên xuống dưới, không có số 1"
label_end: "Vị trí của cùng điểm đó sau cả hai phép dời hình: $x$, $y$, $z$ của nó từ trên xuống dưới, không có số 1"
---
Đây lại là hai phép dời hình của checkpoint 3, và một điểm trong không gian để chúng dời:

$$
A = {{ chain.A | tex }} \qquad B = {{ chain.B | tex }} \qquad X = {{ chain.X | tex }}
$$

{% if chain.stated4 == "code" -%}
Lần này một chương trình nhân hai ma trận trước, rồi áp tích lên điểm. `X` là điểm đó, viết thành một vectơ bốn phần tử kết thúc bằng số 1, và `@` là phép nhân ma trận của numpy:

```python
M = {{ chain.last4 }} @ {{ chain.first4 }}
Y = M @ X
```
{%- else -%}
Lần này hai ma trận được nhân trước, và tích được áp lên điểm. Ở đây $X$ và $Y$ có số 1 là phần tử thứ tư:

$$
Y = M X \qquad \text{với} \quad M = {{ chain.last4 }}{{ chain.first4 }}
$$
{%- endif %}

Vị trí của điểm giữa hai phép dời hình không được lưu lại. Dù vậy, chúng vẫn lần lượt tác động lên nó, và tích cho bạn biết phép nào tác động trước.

## Yêu cầu

1. Điểm ở đâu sau khi phép thứ nhất trong hai phép đã tác động lên nó, và trước khi phép kia tác động?
2. Nó ở đâu sau cả hai phép? Đó là {% if chain.stated4 == "code" %}giá trị mà `Y` chứa{% else %}$Y${% endif %}, bỏ số 1 đi.

## Cần nộp

Hai vị trí đó, mỗi vị trí gồm $x$, $y$ và $z$ từ trên xuống dưới, không có số 1 của toạ độ thuần nhất.

<!-- hints -->
Bạn có cần nhân hai ma trận với nhau không? Hãy dời dấu ngoặc để điểm gặp riêng một ma trận trước. Đó là ma trận nào? Ma trận kia nhận kết quả và làm tiếp.
<!-- /hints -->
