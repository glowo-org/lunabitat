---
title: Nhân và cộng
label_p: "$p = {{ expr }}$ với $u = {{ u | tex }}$ và $v = {{ v | tex }}$: phần tử $x$ ở ô trên, phần tử $y$ ở ô dưới"
---
Hãy nhìn một mũi tên trên giấy kẻ ô. Nó đi $u_x$ bước sang phải và $u_y$ bước lên trên (một số âm thì đi sang trái hoặc xuống dưới). Viết hai số này thành một cột, và bạn có một **vectơ (vector)**:

$$
u = \begin{bmatrix} u_x \\ u_y \end{bmatrix}
$$

Cột số và mũi tên là cùng một vectơ. Bạn tính toán bằng các con số, còn mũi tên cho bạn thấy phép tính đã làm gì.

Bạn có thể làm hai việc với vectơ.

- **Nhân với một số (scale).** Nhân một vectơ với một số $c$, và mọi phần tử đều được nhân với $c$. Mũi tên dài gấp $c$ lần, và một số $c$ âm làm nó chỉ theo hướng ngược lại.
- **Cộng (add).** Cộng hai vectơ theo từng phần tử. Với mũi tên: đi dọc theo $u$, rồi từ chỗ dừng lại đi tiếp dọc theo $v$.

![Trái: $u$, $3u$ và $-u$ nằm trên cùng một đường thẳng. Phải: đi dọc theo $u$, rồi dọc theo $v$, và bạn tới $u + v$.](figure:scale_and_add)

Làm cả hai việc cùng lúc, và bạn có một **tổ hợp tuyến tính (linear combination)** của $u$ và $v$:

$$
a\,u + b\,v
$$

Các số $a$ và $b$ là **hệ số (coefficient)** của nó. Hãy đọc nó như một đường đi: $a$ bước dọc theo $u$, rồi $b$ bước dọc theo $v$. Một hệ số âm nghĩa là bước lùi.

Ví dụ, lấy $u = (2, 1)$ và $v = (1, -3)$, ở đây viết thành hàng cho gọn. Khi đó

$$
3u - 2v = \begin{bmatrix} 6 \\ 3 \end{bmatrix} - \begin{bmatrix} 2 \\ -6 \end{bmatrix} = \begin{bmatrix} 4 \\ 9 \end{bmatrix}
$$

![Cùng tổng đó, vẽ thành một đường đi: ba bước dọc theo $u$ đưa bạn tới $(6, 3)$, rồi hai bước lùi dọc theo $v$ đưa bạn tới $(4, 9)$.](figure:example_walk)

## Nhiệm vụ

Hai vectơ của bạn:

$$
u = {{ u | tex }} \qquad v = {{ v | tex }}
$$

![$u$ và $v$ của bạn, vẽ thành mũi tên.](figure:your_arrows)

Tính $p = {{ expr }}$.

## Cần nộp

Hai phần tử của $p$: phần tử $x$ (sang phải) ở ô trên, phần tử $y$ (lên trên) ở ô dưới.
