---
title: "Hạng và không gian null: một ước lượng bị hỏng"
label_kernel: "Một cơ sở của không gian null của {% if case == 'landings' %}$M = {{ second.M | tex }}${% else %}$K = {{ second.K | tex }}${% endif %}: mỗi vectơ trên một hàng riêng, ba phần tử của nó cách nhau bằng dấu cách"
label_k: "{% if case == 'landings' %}Toạ độ ${{ 'y' if second.line == 'column' else 'x' }}$ của điểm duy nhất mà $F = {{ second.F | tex }}$ chạm tới trên {{ 'cột' if second.line == 'column' else 'hàng' }} ${{ 'x' if second.line == 'column' else 'y' }} = {{ second.at }}$ của ảnh đầu ra{% else %}Giá trị $x'$ mà mọi nghiệm $r$ của $K r = {{ second.xs | tex }}$ cho điểm $Q = ({{ second.Q | join(', ') }})$, tức là $r \cdot ({{ second.Q | join(', ') }}, 1)${% endif %}"
label_one: "{% if case == 'landings' %}Trong các điểm nguồn mà $F$ đưa tới điểm đó, điểm có ${{ second.pin }} = {{ second.pin_value }}$: toạ độ $x$ ở ô trên, toạ độ $y$ ở ô dưới{% else %}Nghiệm $r = (a, b, t_x)$ của $K r = {{ second.xs | tex }}$ có ${{ second.pin }} = 0$: $a$ ở ô trên, $b$ ở ô giữa, $t_x$ ở ô dưới{% endif %}"
---
{% if case == "landings" -%}
Ở khung hình tiếp theo, bộ so khớp trả về ba cặp điểm khớp khác, và phép biến dạng được khớp theo chúng là

$$
F = {{ second.F | tex }}
$$

Hãy đọc nó như $G$: điểm $z$ của ảnh nguồn đi tới $H z + h$ trong ảnh đầu ra, với $H$ ở hai cột đầu của $F$ và $h$ ở cột cuối.

Vòng lặp của checkpoint 3 không dùng được ước lượng này. $H$ không có ma trận nghịch đảo, nên câu hỏi "điểm nào của ảnh nguồn rơi vào điểm ảnh này" không còn một câu trả lời duy nhất.

Lấy điểm đầu ra $P = ({{ second.P | join(", ") }})$. Viết một điểm $(x, y)$ của ảnh nguồn thành vectơ $(x, y, 1)$. $F$ đưa nó tới $P$ khi và chỉ khi

$$
M \begin{bmatrix} x \\ y \\ 1 \end{bmatrix} = 0 \qquad M = \begin{bmatrix} H & h - P \end{bmatrix} = {{ second.M | tex }}
$$

![Ảnh đầu ra: điểm $P$ và {{ "cột" if second.line == "column" else "hàng" }} ${{ "x" if second.line == "column" else "y" }} = {{ second.at }}$ (nét đứt).](figure:your_output)

## Nộp gì

- Một **cơ sở (basis) của không gian null (null space)** của $M$, trong số mọi vectơ $(x, y, w)$ có ba phần tử, với $w$ bất kỳ. Viết mỗi vectơ trên một hàng riêng, các phần tử cách nhau bằng dấu cách. Số vectơ trong cơ sở là một phần của đáp án, và mọi cơ sở của đúng không gian null đều đạt.
- Hầu hết các điểm của ảnh đầu ra không được điểm nào của ảnh nguồn chạm tới. Trên {{ "cột" if second.line == "column" else "hàng" }} ${{ "x" if second.line == "column" else "y" }} = {{ second.at }}$ của ảnh đầu ra, có đúng một điểm được chạm tới. Hãy cho biết toạ độ ${{ "y" if second.line == "column" else "x" }}$ của nó.
- Có nhiều điểm của ảnh nguồn được đưa tới đúng điểm đó. Hãy cho điểm có ${{ second.pin }} = {{ second.pin_value }}$: toạ độ $x$ ở ô trên, toạ độ $y$ ở ô dưới. Gõ cả toạ độ đã cho.
{%- else -%}
Ở khung hình tiếp theo, bộ so khớp trả về ba cặp điểm khớp khác:

$$
({{ second.src[0] | join(", ") }}) \longmapsto ({{ second.dst[0] | join(", ") }}) \qquad ({{ second.src[1] | join(", ") }}) \longmapsto ({{ second.dst[1] | join(", ") }}) \qquad ({{ second.src[2] | join(", ") }}) \longmapsto ({{ second.dst[2] | join(", ") }})
$$

![Bên trái: ba điểm nguồn mới, từ 1 đến 3, và điểm nguồn $Q = ({{ second.Q | join(", ") }})$ (màu cam). Bên phải: các điểm mà chúng rơi vào trong ảnh đầu ra, từ 1′ đến 3′.](figure:your_second_matches)

Bộ ước lượng lập hệ phương trình của checkpoint 1 cho hàng thứ nhất $r = (a, b, t_x)$ của một phép biến dạng, với các $x'$ của ba cặp điểm khớp ở vế phải:

$$
K r = {{ second.xs | tex }} \qquad K = {{ second.K | tex }}
$$

Rồi nó dừng lại với một lỗi: $K$ suy biến (singular). Dù vậy, hệ vẫn có nghiệm.

## Nộp gì

- Một **cơ sở (basis) của không gian null (null space)** của $K$. Viết mỗi vectơ trên một hàng riêng, các phần tử cách nhau bằng dấu cách. Số vectơ trong cơ sở là một phần của đáp án, và mọi cơ sở của đúng không gian null đều đạt.
- Mọi nghiệm $r$ của hệ đều cho điểm nguồn $Q = ({{ second.Q | join(", ") }})$ cùng một giá trị $x' = a\,x + b\,y + t_x$. Hãy cho giá trị $x'$ đó.
- Nghiệm có ${{ second.pin }} = 0$: $a$ ở ô trên, $b$ ở ô giữa, $t_x$ ở ô dưới. Gõ cả số 0.
{%- endif %}
