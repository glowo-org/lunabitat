---
title: Vật thay đổi kích thước
label_shrunk: "Độ dốc của IoU tại $s = {{ s0 }}$"
label_grown: "Độ dốc của IoU tại $s = {{ g }}$"
label_s1: "Kích thước $s$ lớn hơn 1 mà tại đó độ dốc của IoU là $-{{ show.k }}$"
---
Chiếc xe tiến lại gần máy ảnh, và nó to lên trong ảnh. Hoặc nó chạy ra xa, và nó nhỏ đi. Tâm của nó vẫn nằm ở tâm của hộp (box).

Sau một lúc, mỗi cạnh của vật (object) dài gấp $s$ lần cạnh tương ứng của hộp. Tại $s = 1$, hộp vừa khít vật.

![Hộp (xanh dương) và vật (cam), ở hai kích thước $s$.](figure:two_sizes)

Vậy IoU phụ thuộc vào một con số, $s$. Độ dốc (slope) của nó cho biết IoU thay đổi bao nhiêu khi kích thước thay đổi một chút.

## Độ dốc của một luỹ thừa

Để làm việc này, bạn cần một quy tắc. Với mọi số $n$, độ dốc của $s^n$ là

$$
n\,s^{n-1}
$$

Ví dụ, độ dốc của $s^3$ tại $s = 2$ là $3 \cdot 2^2 = 12$. Số $n$ cũng có thể âm: $\frac{1}{s}$ là luỹ thừa $s^{-1}$.

## Cần nộp

- Độ dốc của IoU tại $s = {{ s0 }}$, khi vật nhỏ hơn hộp.
- Độ dốc của IoU tại $s = {{ g }}$, khi vật lớn hơn hộp.
- Kích thước $s$ lớn hơn 1 mà tại đó độ dốc của IoU là $-{{ show.k }}$.

Độ dốc có dấu: nó âm ở nơi IoU giảm khi $s$ tăng.

<!-- hints -->
IoU tính từ hai diện tích: đó là $s$ mũ mấy?

<!-- hint -->
Khi $s > 1$, diện tích nào nằm ở tử số?
<!-- /hints -->
