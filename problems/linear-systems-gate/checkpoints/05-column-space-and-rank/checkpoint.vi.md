---
title: "Không gian cột và hạng: một ma trận chạm tới được những gì"
label_reach: "Một cơ sở của không gian cột của {% if case == 'landings' %}$K = {{ third.matrix | tex }}${% else %}$T = {{ third.matrix | tex }}${% endif %}: mỗi vectơ trên một hàng riêng, ba thành phần của nó cách nhau bằng dấu cách"
label_k: "{% if case == 'landings' %}Giá trị duy nhất của $k$ để $K r = {{ third.rhs | tex }}$ có nghiệm{% else %}Giá trị duy nhất của $k$ để $T$ chạm tới vectơ $({{ third.at }}, k, 1)$, tức điểm $({{ third.at }}, k)$ của ảnh ra{% endif %}"
---
{% if case == "landings" -%}
Một khung hình sau đó, bộ so khớp lại trả về ba cặp điểm khớp, nhưng lần này nó làm mất giá trị $x'$ của cặp thứ ba. Các điểm nguồn của chúng là

$$
({{ third.src[0] | join(", ") }}) \qquad ({{ third.src[1] | join(", ") }}) \qquad ({{ third.src[2] | join(", ") }})
$$

![Ba điểm nguồn mới, từ 1 đến 3.](figure:third_points)

Bộ ước lượng (estimator) lập hệ phương trình của checkpoint 1 cho hàng thứ nhất $r = (a, b, t_x)$ của một phép biến dạng, với các giá trị $x'$ của ba cặp điểm khớp ở vế phải. Giá trị bị mất là ẩn $k$:

$$
K r = {{ third.rhs | tex }} \qquad K = {{ third.matrix | tex }}
$$

**Không gian cột** (column space) của $K$ gồm mọi vế phải mà hệ chạm tới được: tất cả các vectơ $K r$.

## Cần nộp

- Một **cơ sở của không gian cột** (basis of the column space) của $K$. Viết mỗi vectơ trên một hàng riêng, các thành phần cách nhau bằng dấu cách. Cơ sở có bao nhiêu vectơ cũng là một phần của đáp án, và cơ sở nào của đúng không gian đó cũng được chấp nhận.
- Hệ có nghiệm với đúng một giá trị của $k$. Hãy cho biết giá trị $k$ đó.
{%- else -%}
Một khung hình sau đó, bộ ước lượng lại trả về một phép biến dạng. Thêm hàng $(0, 0, 1)$ vào dưới hai hàng của nó, ta được ma trận

$$
T = {{ third.matrix | tex }}
$$

Ma trận này đưa vectơ $(x, y, 1)$ của một điểm nguồn tới vectơ $(x', y', 1)$ của điểm mà nó rơi vào trong ảnh ra.

![Ảnh ra, và cột $x = {{ third.at }}$ của nó (nét đứt).](figure:third_column)

**Không gian cột** (column space) của $T$ gồm mọi vectơ mà $T$ chạm tới được: tất cả các vectơ $T v$, với $v$ là vectơ bất kỳ có ba thành phần.

## Cần nộp

- Một **cơ sở của không gian cột** (basis of the column space) của $T$. Viết mỗi vectơ trên một hàng riêng, các thành phần cách nhau bằng dấu cách. Cơ sở có bao nhiêu vectơ cũng là một phần của đáp án, và cơ sở nào của đúng không gian đó cũng được chấp nhận.
- $T$ chạm tới vectơ $({{ third.at }}, k, 1)$, tức một điểm trên cột $x = {{ third.at }}$ của ảnh ra, với đúng một giá trị của $k$. Hãy cho biết giá trị $k$ đó.
{%- endif %}
