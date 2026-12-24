---
title: "Hạng và không gian null: một ước lượng bị hỏng"
label_kernel: "Một cơ sở của không gian null của {% if case == 'landings' %}$M = {{ second.M | tex }}${% else %}$K = {{ second.K | tex }}${% endif %}: mỗi vectơ trên một hàng riêng, ba thành phần của nó cách nhau bằng dấu cách"
label_k: "{% if case == 'landings' %}Toạ độ ${{ 'y' if second.line == 'column' else 'x' }}$ của điểm duy nhất mà $F = {{ second.F | tex }}$ chạm tới trên {{ 'cột' if second.line == 'column' else 'hàng' }} ${{ 'x' if second.line == 'column' else 'y' }} = {{ second.at }}$ của ảnh đầu ra{% else %}Giá trị $x'$ mà mọi nghiệm $r$ của $K r = {{ second.xs | tex }}$ cho điểm $Q = ({{ second.Q | join(', ') }})$, tức là $r \cdot ({{ second.Q | join(', ') }}, 1)${% endif %}"
label_one: "{% if case == 'landings' %}Trong các điểm nguồn mà $F$ đưa tới điểm đó, điểm có ${{ second.pin }} = {{ second.pin_value }}$: toạ độ $x$ ở ô trên, toạ độ $y$ ở ô dưới{% else %}Nghiệm $r = (a, b, t_x)$ của $K r = {{ second.xs | tex }}$ có ${{ second.pin }} = 0$: $a$ ở ô trên, $b$ ở ô giữa, $t_x$ ở ô dưới{% endif %}"
---
{% if case == "landings" -%}
Ở khung hình tiếp theo, bộ so khớp trả về ba cặp điểm khớp khác. Phép biến dạng tính được từ chúng là

$$
F = {{ second.F | tex }}
$$

Hãy đọc nó như $G$: điểm $z$ của ảnh nguồn đi tới $H z + h$ trong ảnh đầu ra, với $H$ là hai cột đầu của $F$ và $h$ là cột cuối. Vòng lặp của checkpoint 3 không dùng được ước lượng này, vì $H$ không có ma trận nghịch đảo.

Xét điểm $P = ({{ second.P | join(", ") }})$ của ảnh đầu ra. Viết một điểm $(x, y)$ của ảnh nguồn thành vectơ $(x, y, 1)$. $F$ đưa điểm đó tới $P$ khi và chỉ khi

$$
M \begin{bmatrix} x \\ y \\ 1 \end{bmatrix} = 0 \qquad M = \begin{bmatrix} H & h - P \end{bmatrix} = {{ second.M | tex }}
$$

![Ảnh đầu ra: điểm $P$ và {{ "cột" if second.line == "column" else "hàng" }} ${{ "x" if second.line == "column" else "y" }} = {{ second.at }}$ (nét đứt).](figure:your_output)

## Cần nộp

- Một **cơ sở của không gian null** (basis of the null space) của $M$, tính trong mọi vectơ $(x, y, w)$ có ba thành phần, với $w$ bất kỳ. Viết mỗi vectơ trên một hàng riêng, các thành phần cách nhau bằng dấu cách. Cơ sở có bao nhiêu vectơ cũng là một phần của đáp án, và cơ sở nào của đúng không gian null đó cũng được chấp nhận.
- Trên {{ "cột" if second.line == "column" else "hàng" }} ${{ "x" if second.line == "column" else "y" }} = {{ second.at }}$ của ảnh đầu ra, $F$ chỉ chạm tới đúng một điểm. Hãy cho biết toạ độ ${{ "y" if second.line == "column" else "x" }}$ của điểm đó.
- Có nhiều điểm của ảnh nguồn cùng được đưa tới điểm đó. Hãy cho biết điểm có ${{ second.pin }} = {{ second.pin_value }}$: toạ độ $x$ ở ô trên, toạ độ $y$ ở ô dưới. Gõ cả toạ độ đã cho sẵn.
{%- else -%}
Ở khung hình tiếp theo, bộ so khớp trả về ba cặp điểm khớp khác:

$$
({{ second.src[0] | join(", ") }}) \longmapsto ({{ second.dst[0] | join(", ") }}) \qquad ({{ second.src[1] | join(", ") }}) \longmapsto ({{ second.dst[1] | join(", ") }}) \qquad ({{ second.src[2] | join(", ") }}) \longmapsto ({{ second.dst[2] | join(", ") }})
$$

![Trái: ba điểm nguồn mới, từ 1 đến 3, và điểm nguồn $Q = ({{ second.Q | join(", ") }})$ (cam). Phải: chỗ ba điểm đó rơi vào trong ảnh đầu ra, từ 1′ đến 3′.](figure:your_second_matches)

Bộ ước lượng (estimator) lập lại hệ phương trình của checkpoint 1 cho hàng thứ nhất $r = (a, b, t_x)$ của một phép biến dạng, với các giá trị $x'$ của ba cặp điểm khớp ở vế phải:

$$
K r = {{ second.xs | tex }} \qquad K = {{ second.K | tex }}
$$

Rồi nó dừng lại và báo lỗi: $K$ suy biến (singular). Dù vậy, hệ này vẫn có nghiệm.

## Cần nộp

- Một **cơ sở của không gian null** (basis of the null space) của $K$. Viết mỗi vectơ trên một hàng riêng, các thành phần cách nhau bằng dấu cách. Cơ sở có bao nhiêu vectơ cũng là một phần của đáp án, và cơ sở nào của đúng không gian null đó cũng được chấp nhận.
- Mọi nghiệm $r$ của hệ đều cho điểm nguồn $Q = ({{ second.Q | join(", ") }})$ cùng một giá trị $x' = a\,x + b\,y + t_x$. Hãy cho biết giá trị $x'$ đó.
- Nghiệm có ${{ second.pin }} = 0$: $a$ ở ô trên, $b$ ở ô giữa, $t_x$ ở ô dưới. Gõ cả số 0.
{%- endif %}
