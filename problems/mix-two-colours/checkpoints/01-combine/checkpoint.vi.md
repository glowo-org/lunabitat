---
title: Nhân và cộng
label_p: "$p = {{ expr }}$ với $u = {{ u | tex }}$ và $v = {{ v | tex }}$: phần tử $x$ ở ô trên, phần tử $y$ ở ô dưới"
---
Hãy nhìn một mũi tên trên giấy kẻ ô. Nó đi $u_x$ ô sang phải và $u_y$ ô lên trên (số âm thì đi sang trái hoặc xuống dưới). Viết hai số này thành một cột, bạn có một **vectơ (vector)**:

$$
u = \begin{bmatrix} u_x \\ u_y \end{bmatrix}
$$

Bạn làm được hai việc với vectơ.

- **Nhân với một số (scale).** Nhân mọi phần tử với một số $c$. Mũi tên dài gấp $c$ lần, và nếu $c$ âm thì nó quay sang hướng ngược lại.
- **Cộng (add).** Cộng hai vectơ theo từng phần tử. Với mũi tên: đi dọc theo $u$, rồi từ chỗ dừng lại đi tiếp dọc theo $v$.

Làm cả hai việc, bạn có một **tổ hợp tuyến tính (linear combination)** của $u$ và $v$:

$$
a\,u + b\,v
$$

Hai số $a$ và $b$ là các **hệ số (coefficient)** của nó. Hãy đọc nó như một đường đi: $a$ bước dọc theo $u$, rồi $b$ bước dọc theo $v$, mỗi bước dài bằng cả mũi tên. Hệ số âm nghĩa là bước lùi.

Ví dụ, lấy $u = (2, 1)$ và $v = (1, -3)$, ở đây viết thành hàng cho gọn. Khi đó

$$
3u - 2v = \begin{bmatrix} 6 \\ 3 \end{bmatrix} - \begin{bmatrix} 2 \\ -6 \end{bmatrix} = \begin{bmatrix} 4 \\ 9 \end{bmatrix}
$$

![Vẫn tổng đó, vẽ thành đường đi: ba bước dọc theo $u$, rồi hai bước lùi dọc theo $v$.](figure:example_walk)

## Nhiệm vụ

Hai vectơ của bạn:

$$
u = {{ u | tex }} \qquad v = {{ v | tex }}
$$

![$u$ và $v$ của bạn, vẽ thành mũi tên.](figure:your_arrows)

Tính $p = {{ expr }}$.

## Cần nộp

Hai phần tử của $p$: phần tử $x$ (sang phải) ở ô trên, phần tử $y$ (lên trên) ở ô dưới.
