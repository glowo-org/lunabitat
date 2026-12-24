---
title: "Tích ma trận: gộp hai bước làm một"
label_M: "Ma trận duy nhất $M$ làm được việc của {% if stated == 'words' %}quy trình áp dụng $A$ trước, rồi $B${% elif stated == 'lines' %}hai dòng `mid = A @ x` và `out = B @ mid`, sao cho `out = M @ x`{% else %}dòng `out = B @ (A @ x)`, sao cho `out = M @ x`{% endif %}, với $A = {{ A | tex }}$ và $B = {{ B | tex }}$: điền từng phần tử như khi bạn viết trên giấy"
---
Hai bước của quy trình, viết thành ma trận:

$$
A = {{ A | tex }} \qquad B = {{ B | tex }}
$$

![Màn hình của bạn, $y$ hướng xuống: nơi mỗi bước đưa $e_1 = (1, 0)$ (xanh dương) và $e_2 = (0, 1)$ (cam) tới.](figure:two_steps)

{% if stated == "words" -%}
Quy trình áp dụng **$A$ trước, rồi $B$**: mọi điểm của mảnh ảnh đi qua $A$, rồi kết quả lại đi qua $B$.
{%- elif stated == "lines" -%}
Đoạn mã của quy trình di chuyển một điểm `x`, là một cột gồm hai số, bằng hai dòng:

```python
mid = A @ x
out = B @ mid
```

`@` là phép nhân của numpy giữa một ma trận và một vectơ, và giữa hai ma trận.
{%- else -%}
Đoạn mã của quy trình di chuyển một điểm `x`, là một cột gồm hai số, bằng một dòng:

```python
out = B @ (A @ x)
```

`@` là phép nhân của numpy giữa một ma trận và một vectơ, và giữa hai ma trận.
{%- endif %}

## Cần nộp

Một ma trận $M$ duy nhất làm trọn cả quy trình, điền từng phần tử như khi bạn viết trên giấy: {% if stated == "words" %}quy trình đưa mọi điểm $x$, viết thành cột, tới $Mx${% else %}`M @ x` cho ra đúng `out` của đoạn mã, với mọi điểm `x`{% endif %}.
