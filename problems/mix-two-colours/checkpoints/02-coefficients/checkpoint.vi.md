---
title: Tìm các hệ số
label_a: "Hệ số $a$ của $u$ trong $a\,u + b\,v = w$, với $u = {{ u | tex }}$, $v = {{ v | tex }}$ và $w = {{ w | tex }}$"
label_b: "Hệ số $b$ của $v$ trong cùng phương trình đó"
---
Vẫn hai mũi tên như trước. Lần này bạn được cho điểm cuối $w$, và bạn đi tìm các hệ số:

$$
u = {{ u | tex }} \qquad v = {{ v | tex }} \qquad w = {{ w | tex }}
$$

![$u$ và $v$ của bạn, và điểm $w$.](figure:your_target)

## Nhiệm vụ

Tìm hai số $a$ và $b$ sao cho

$$
a\,u + b\,v = w
$$

## Cần nộp

$a$, hệ số của $u$, và $b$, hệ số của $v$.

## Cách làm

Hãy hình dung tất cả các đường đi dọc theo $u$ và $v$ cùng lúc. Chúng vẽ ra một lưới nghiêng, với các đường dọc theo $u$ và các đường dọc theo $v$. Điểm $w$ nằm trên lưới này, và các hệ số của nó cho biết nằm ở đâu: bao nhiêu bước dọc theo $u$, bao nhiêu bước dọc theo $v$.

![Ví dụ bên dưới: $u = (2, 1)$, $v = (1, -3)$ và $w = (9, 8)$. Trên lưới nghiêng, $w$ ở chỗ 5 bước dọc theo $u$ và 1 bước lùi dọc theo $v$.](figure:example_grid)

Để tìm các hệ số bằng con số, hãy dùng một điều: hai vectơ bằng nhau khi các phần tử của chúng bằng nhau. Nên phương trình vectơ này là hai phương trình bình thường, một cho các phần tử $x$ và một cho các phần tử $y$:

$$
a\,u_x + b\,v_x = w_x \qquad a\,u_y + b\,v_y = w_y
$$

Thay số của bạn vào và giải hai phương trình như thường lệ. Nhân mỗi phương trình với một số sao cho $a$ có cùng hệ số ở cả hai. Lấy phương trình này trừ phương trình kia: $a$ biến mất, chỉ còn lại $b$.

Sau đó kiểm tra: tính $a\,u + b\,v$ như ở checkpoint 1. Nếu bạn không được $w$, thì đã có chỗ sai trên đường đi.

## Ví dụ

Với $u = (2, 1)$, $v = (1, -3)$ và $w = (9, 8)$, hai phương trình là

$$
2a + b = 9 \qquad a - 3b = 8
$$

Phương trình thứ hai cho biết $a = 8 + 3b$. Thay vào phương trình thứ nhất: $16 + 7b = 9$, nên $b = -1$ và $a = 5$. Kiểm tra: $5u - v = (10, 5) - (1, -3) = (9, 8)$.
