---
title: Một trọng số
label_lw: "Ảnh thứ nhất, với đặc trưng $x = {{ show.x }}$: độ dốc của log-loss của nó tính theo trọng số $w$"
label_lw2: "Ảnh thứ hai, với đặc trưng $x = {{ show.x2 }}$: độ dốc của log-loss của nó tính theo trọng số $w$"
---
Lớp cuối của mạng tạo ra điểm số (score) dưới dạng một tổng. Một **trọng số (weight)** $w$ nằm trong một số hạng của tổng đó:

$$
z = w \cdot x + \text{các số hạng khác, không có } w
$$

Ở đây $x$ là một **đặc trưng (feature)**, một con số mà các lớp phía trước đã tính ra cho bức ảnh này. Trọng số thì ảnh nào cũng như nhau, đặc trưng thì không.

![Lớp cuối, với từng ảnh trong hai ảnh của bạn: các đặc trưng ở bên trái, điểm số ở bên phải. Đường đậm là trọng số $w$, và nó bắt đầu từ đặc trưng $x$.](figure:last_layer)

## Hai bức ảnh

- Ảnh thứ nhất là ảnh ở checkpoint 3. {% if show.bird %}Nó có chim{% else %}Nó không có chim{% endif %}, và điểm số của nó là $z = {{ show.z3 }}$. Đặc trưng của nó là $x = {{ show.x }}$.
- {% if show.bird %}Ảnh thứ hai không có chim{% else %}Ảnh thứ hai có chim{% endif %}, và điểm số của nó là $z = {{ show.z4 }}$. Vậy ở đây mạng đúng, nhưng không chắc chắn. Đặc trưng của nó là $x = {{ show.x2 }}$.

Như trước, log-loss là $-\ln p$ với ảnh có chim. Với ảnh không có chim, nó là $-\ln(1 - p)$.

## Cần nộp

- Độ dốc (slope) của log-loss của ảnh thứ nhất tính theo $w$.
- Độ dốc của log-loss của ảnh thứ hai tính theo $w$.

Ghi cả hai kèm dấu.

<!-- hints -->
$w$ đổi một chút: $z$ đổi bao nhiêu?
<!-- /hints -->
