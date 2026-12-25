---
title: "Ma trận hiệp phương sai: cụm nằm ở đâu, và trải ra thế nào"
label_mean: "Trung bình $\mu$ của {{ n }} mẫu của bạn: $a$ ở ô trên, $b$ ở ô dưới"
label_C: "Ma trận hiệp phương sai $C$ của {{ n }} mẫu của bạn: phương sai của $a$ ở góc trên bên trái, phương sai của $b$ ở góc dưới bên phải. Phân số thì gõ nguyên dạng, chẳng hạn `47/5`"
---
Bộ theo dõi (tracker) đã lấy {{ n }} mẫu (sample) của vật. Đây là sắc độ (chroma) của chúng, mỗi hàng một mẫu:

$$
P = {{ P | tex }}
$$

![{{ n }} mẫu của bạn trong mặt phẳng sắc độ, mỗi mẫu được vẽ bằng màu của chính nó, tất cả ở cùng một độ sáng.](figure:samples)

**Trung bình** $\mu$ của các mẫu là trung bình của từng cột của $P$: nó cho biết cụm nằm ở đâu.

**Ma trận hiệp phương sai (covariance matrix)** $C$ của các mẫu cho biết cụm trải ra thế nào. Nó có hai hàng và hai cột: phương sai (variance) của các số $a$ của các mẫu ở góc trên bên trái, phương sai của các số $b$ ở góc dưới bên phải, và hiệp phương sai (covariance) của $a$ và $b$ ở hai chỗ còn lại.

## Cần nộp

- $\mu$: $a$ ở ô trên và $b$ ở ô dưới.
- $C$: hai hàng, mỗi hàng hai ô. Mọi phần tử phải chính xác. Phân số thì gõ nguyên dạng, chẳng hạn `47/5`.
