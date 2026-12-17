---
title: "Tích ma trận: gộp hai bước làm một"
label_M: "Ma trận duy nhất $M$ làm được việc của {% if stated == 'words' %}quy trình áp dụng $A$ trước, rồi $B${% elif stated == 'lines' %}hai dòng `mid = A @ x` và `out = B @ mid`, sao cho `out = M @ x`{% else %}dòng `out = B @ (A @ x)`, sao cho `out = M @ x`{% endif %}, với $A = {{ A | tex }}$ và $B = {{ B | tex }}$: điền từng phần tử như khi bạn viết trên giấy"
---
Hai bước của quy trình, viết thành ma trận:

$$
A = {{ A | tex }} \qquad B = {{ B | tex }}
$$

![Mỗi bước trên màn hình của bạn, $y$ hướng xuống, được vẽ bằng nơi nó đưa $e_1 = (1, 0)$ (xanh dương) và $e_2 = (0, 1)$ (cam) tới. Hai mũi tên này là các cột của ma trận của bước đó.](figure:two_steps)

Một điểm là một cột, và ma trận đứng bên trái điểm mà nó di chuyển.

{% if stated == "words" -%}
Quy trình áp dụng **$A$ trước, rồi $B$**: mọi điểm của mảnh ảnh đi qua $A$, và kết quả đi ra lại đi qua $B$.
{%- elif stated == "lines" -%}
Mã của quy trình di chuyển một điểm `x`, một cột gồm hai số, trong hai dòng:

```python
mid = A @ x
out = B @ mid
```

`@` là phép nhân của numpy giữa một ma trận và một vectơ, và giữa hai ma trận.
{%- else -%}
Mã của quy trình di chuyển một điểm `x`, một cột gồm hai số, trong một dòng:

```python
out = B @ (A @ x)
```

`@` là phép nhân của numpy giữa một ma trận và một vectơ, và giữa hai ma trận.
{%- endif %}

## Cần nộp

Ma trận duy nhất $M$ làm cả quy trình trong một lần: {% if stated == "words" %}$Mx$ là nơi quy trình đặt điểm $x$, với mọi $x${% else %}`M @ x` cho ra `out` của đoạn mã, với mọi điểm `x`{% endif %}. Điền từng phần tử như khi bạn viết trên giấy: biểu mẫu có hai hàng, mỗi hàng hai ô.
