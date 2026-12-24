---
title: Thừa một hướng
label_dep: "Hai số $\alpha$ và $\beta$ sao cho $b_3 = \alpha\,b_1 + \beta\,b_2$, với $b_1 = {{ b1 | tex }}$, $b_2 = {{ b2 | tex }}$ và $b_3 = {{ b3 | tex }}$: $\alpha$ ở ô trên, $\beta$ ở ô dưới"
label_recipe: "Cách đi $(r_1, r_2, r_3)$ sao cho $q - o = r_1\,b_1 + r_2\,b_2 + r_3\,b_3$ và $r_3 = {{ t }}$, với $o = ({{ o | join(', ') }})$ và $q = ({{ q | join(', ') }})$: $r_1$ ở ô trên, $r_2$ ở ô giữa, $r_3$ ở ô dưới"
---
Không có gì cấm bạn đặt thêm một bước thứ ba, $b_3$. Trên bảng ví dụ của checkpoint 1, hãy lấy $b_3 = (-2, 5)$. Một bước dọc theo $b_1$ và hai bước dọc theo $b_2$ dẫn tới cùng một đỉnh với một bước dọc theo $b_3$:

$$
b_3 = b_1 + 2\,b_2 \qquad \text{hay} \qquad b_1 + 2\,b_2 - b_3 = 0
$$

![Bảng ví dụ. Một bước dọc theo $b_1$, hai bước dọc theo $b_2$, rồi một bước lùi dọc theo $b_3$: đường đi quay về $o$.](figure:example_loop)

Dạng thứ hai là một đường đi kết thúc ở đúng chỗ nó bắt đầu: một vòng kín. Các vectơ tạo được một vòng kín thì **phụ thuộc tuyến tính (linearly dependent)**: có một tổ hợp của chúng cho ra vectơ không, mà không phải mọi hệ số đều bằng 0. Nếu chỉ tổ hợp có mọi hệ số bằng 0 mới cho ra vectơ không, thì chúng **độc lập tuyến tính (linearly independent)**.

Một **cách đi** tới điểm ảnh $q$ được dùng cả ba bước: đó là các số $r_1$, $r_2$, $r_3$ sao cho

$$
q - o = r_1\,b_1 + r_2\,b_2 + r_3\,b_3
$$

Toạ độ ở checkpoint 1 là một cách đi, với $r_3 = 0$. Vì có vòng kín, đó không phải là cách duy nhất.

## Nhiệm vụ

Bảng của bạn ở checkpoint 1, thêm một bước thứ ba:

$$
o = ({{ o | join(', ') }}) \qquad b_1 = {{ b1 | tex }} \qquad b_2 = {{ b2 | tex }} \qquad b_3 = {{ b3 | tex }}
$$

Điểm ảnh vẫn là $q = ({{ q | join(', ') }})$, có toạ độ $c = ({{ k1.c | join(', ') }})$ trong cơ sở $b_1$, $b_2$.

![Bảng của bạn với ba bước, và điểm ảnh $q$.](figure:your_three)

1. Viết bước thứ ba qua hai bước đầu: tìm $\alpha$ và $\beta$ sao cho $b_3 = \alpha\,b_1 + \beta\,b_2$.
2. Tìm cách đi tới $q$ có đúng {{ t | abs }} bước {{ 'lùi ' if t < 0 else '' }}dọc theo $b_3$, tức là cách đi có $r_3 = {{ t }}$.

## Cần nộp

- $\alpha$ ở ô trên và $\beta$ ở ô dưới.
- Cách đi: $r_1$ ở ô trên, $r_2$ ở ô giữa và $r_3 = {{ t }}$ ở ô dưới. Hãy gõ cả $r_3$, dù nó đã được cho.

Phân số thì cứ gõ nguyên dạng, ví dụ `7/3`.

<!-- hints -->
Bắt đầu từ $c$: các bước $b_3$ thay cho những bước nào?
<!-- /hints -->
