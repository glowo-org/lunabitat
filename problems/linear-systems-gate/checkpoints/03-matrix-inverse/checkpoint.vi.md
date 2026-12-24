---
title: "Ma trận nghịch đảo: từ ảnh ra về ảnh nguồn"
label_N: "Ma trận $N$, hai hàng và ba cột, của ánh xạ hoàn tác phép biến dạng $G = {{ G | tex }}$: nó đưa một điểm $w$ của ảnh ra tới $B w + s$ trong ảnh nguồn, với $B$ ở hai cột đầu và $s$ ở cột cuối. Từng phần tử như khi bạn viết trên giấy"
label_source: "Điểm của ảnh nguồn mà $G$ đưa tới điểm ảnh $({{ pixel | join(', ') }})$ của ảnh ra: toạ độ $x$ ở ô trên, toạ độ $y$ ở ô dưới"
---
Vẫn phép biến dạng đó:

$$
G = {{ G | tex }}
$$

Nó đưa điểm $z$ của ảnh nguồn tới $A z + t$ trong ảnh ra, với $A$ là hai cột đầu của $G$ và $t$ là cột cuối.

Để vẽ ảnh ra, một vòng lặp đi qua từng điểm ảnh (pixel) của nó. Với mỗi điểm ảnh, vòng lặp cần biết phải đọc màu tại điểm nào của ảnh nguồn, nên nó dùng ánh xạ **hoàn tác** (undo) phép biến dạng. Ma trận của ánh xạ này có cùng dạng với $G$ và được đọc theo cùng một cách:

$$
N = \begin{bmatrix} B & s \end{bmatrix} \qquad \text{đưa điểm } w \text{ của ảnh ra tới } \quad B w + s \quad \text{trong ảnh nguồn}
$$

![Ảnh ra: chỗ ba cặp điểm khớp của checkpoint 1 rơi vào (xanh lá, từ 1′ đến 3′), và điểm ảnh $w = ({{ pixel | join(", ") }})$.](figure:your_pixel)

## Cần nộp

- $N$, từng phần tử như khi bạn viết trên giấy.
- Điểm của ảnh nguồn mà phép biến dạng đưa tới điểm ảnh $w = ({{ pixel | join(", ") }})$ của ảnh ra: toạ độ $x$ ở ô trên, toạ độ $y$ ở ô dưới.
