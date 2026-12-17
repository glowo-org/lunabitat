---
title: "Ma trận nghịch đảo: từ ảnh đầu ra về ảnh nguồn"
label_N: "Ma trận $N$, hai hàng và ba cột, của ánh xạ hoàn tác phép biến dạng $G = {{ G | tex }}$: nó đưa một điểm $w$ của ảnh đầu ra tới $B w + s$ trong ảnh nguồn, với $B$ ở hai cột đầu và $s$ ở cột cuối. Điền từng phần tử như khi bạn viết trên giấy"
label_source: "Điểm của ảnh nguồn mà $G$ đưa tới điểm ảnh (pixel) đầu ra $({{ pixel | join(', ') }})$: toạ độ $x$ ở ô trên, toạ độ $y$ ở ô dưới"
---
Lại là phép biến dạng đó:

$$
G = {{ G | tex }}
$$

Nó đưa điểm $z$ của ảnh nguồn tới $A z + t$ trong ảnh đầu ra, với $A$ ở hai cột đầu của $G$ và $t$ ở cột cuối.

Để vẽ ảnh đầu ra, một vòng lặp đi qua các điểm ảnh (pixel) của ảnh đầu ra. Với mỗi điểm ảnh, nó cần biết điểm nào của ảnh nguồn để đọc màu. Vì vậy nó dùng ánh xạ **hoàn tác** (undo) phép biến dạng. Ánh xạ đó có một ma trận cùng dạng với $G$, đọc theo cùng cách:

$$
N = \begin{bmatrix} B & s \end{bmatrix} \qquad \text{đưa điểm } w \text{ của ảnh đầu ra tới } \quad B w + s \quad \text{trong ảnh nguồn}
$$

![Ảnh đầu ra: nơi ba cặp điểm khớp của checkpoint 1 rơi vào (màu xanh lá, từ 1′ đến 3′), và điểm ảnh $w = ({{ pixel | join(", ") }})$.](figure:your_pixel)

## Nộp gì

- $N$, từng phần tử như khi bạn viết trên giấy: biểu mẫu có hai hàng, mỗi hàng ba ô.
- Điểm của ảnh nguồn mà phép biến dạng đưa tới điểm ảnh đầu ra $w = ({{ pixel | join(", ") }})$: toạ độ $x$ ở ô trên, toạ độ $y$ ở ô dưới.
