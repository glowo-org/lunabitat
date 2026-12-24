---
title: Cột thứ nhất
label_l21: "Hệ số nhân $\ell_{21}$: số nhân vào hàng 1 của $M = {{ M | tex }}$ trước khi trừ hàng đó khỏi hàng 2"
label_l31: "Hệ số nhân $\ell_{31}$: số nhân vào hàng 1 của $M$ trước khi trừ hàng đó khỏi hàng 3"
label_M1: "Ma trận $M_1$: $M$ sau cả hai phép trừ, từng phần tử như khi bạn viết trên giấy"
---
## Các cặp điểm ghép của bạn

- Cặp 1: điểm $({{ src[0] | join(", ") }})$ rơi vào $({{ dst[0] | join(", ") }})$.
- Cặp 2: điểm $({{ src[1] | join(", ") }})$ rơi vào $({{ dst[1] | join(", ") }})$.
- Cặp 3: điểm $({{ src[2] | join(", ") }})$ rơi vào $({{ dst[2] | join(", ") }})$.

![Ba điểm của bạn (đen) và chỗ chúng phải rơi vào (xanh lục): điểm 1 vào $1'$, điểm 2 vào $2'$, điểm 3 vào $3'$.](figure:your_matches)

Bạn cần tìm ánh xạ affine (affine map) làm được cả ba. Thay các cặp điểm ghép vào công thức $x' = a\,x + b\,y + c$ của nó, mỗi cặp cho một phương trình:

$$
\begin{aligned} {{ left_x[0] }} &= {{ xs[0] }} \\ {{ left_x[1] }} &= {{ xs[1] }} \\ {{ left_x[2] }} &= {{ xs[2] }} \end{aligned}
$$

Công thức $y' = d\,x + e\,y + f$ cho thêm ba phương trình nữa, với các ẩn $d$, $e$ và $f$. Các số ở vế trái vẫn như trên, vì chúng đến từ cùng ba điểm. Vậy bạn có hai hệ phương trình với chung một ma trận $M$:

$$
M \begin{bmatrix} a \\ b \\ c \end{bmatrix} = {{ xs | tex }} \qquad M \begin{bmatrix} d \\ e \\ f \end{bmatrix} = {{ ys | tex }} \qquad M = {{ M | tex }}
$$

Hàng $i$ của $M$ là $(x_i, y_i, 1)$: điểm của cặp $i$, kèm một số 1 cho phép dịch. Lúc này bạn chỉ làm việc với $M$; vế phải (right-hand side) để sau.

## Một bước khử

Lấy một phương trình trừ đi một bội của phương trình khác: nghiệm không đổi, và nếu chọn đúng bội, một ẩn sẽ biến mất. Ví dụ:

$$
2a + b = 7 \qquad 12a + 7b = 45
$$

Lấy phương trình thứ hai trừ đi 6 lần phương trình thứ nhất, và $a$ biến mất:

$$
(12 - 6 \cdot 2)\,a + (7 - 6 \cdot 1)\,b = 45 - 6 \cdot 7 \qquad \text{tức là} \qquad b = 3
$$

Số 2 đứng trước $a$ là **phần tử trụ (pivot)**. Số 6 là **hệ số nhân (multiplier)**: phần tử bạn muốn khử, chia cho phần tử trụ, $12 / 2$.

![Ví dụ viết thành ma trận: phần tử trụ (xanh dương) và phần tử cần khử (cam), trước và sau bước ${\text{hàng 2} - 6 \cdot \text{hàng 1}}$.](figure:example_step)

## Quy ước

Các quy ước này dùng cho cả bài.

- Các hàng của $M$ giữ nguyên thứ tự của các cặp điểm ghép. Bạn không bao giờ đổi chỗ hai hàng, cũng không bao giờ nhân hay chia riêng một hàng cho một số.
- Bạn chỉ được làm một loại bước: ${\text{hàng } i - \ell_{ij} \cdot \text{hàng } j}$, với hàng $j$ nằm trên hàng $i$. Kết quả thay cho hàng $i$.
- Hệ số nhân $\ell_{ij}$ là số nhân vào hàng $j$ trước khi *trừ* hàng đó khỏi hàng $i$. Hãy đọc phần tử cần khử và phần tử trụ từ ma trận đang có ngay trước bước đó.

## Nhiệm vụ

Làm bước đầu tiên trên $M$ của bạn: dùng hàng 1 để khử các phần tử bên dưới nó trong cột 1. Đó là hai phép trừ, ${\text{hàng 2} - \ell_{21} \cdot \text{hàng 1}}$ và ${\text{hàng 3} - \ell_{31} \cdot \text{hàng 1}}$. Gọi ma trận sau cả hai phép trừ là $M_1$.

## Cần nộp

- Hai hệ số nhân, $\ell_{21}$ và $\ell_{31}$. Hệ số nhân có thể âm, và có thể là phân số.
- $M_1$, từng phần tử như khi bạn viết trên giấy.
