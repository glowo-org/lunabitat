---
title: Cột thứ nhất
label_l21: "Hệ số nhân $\ell_{21}$: số mà hàng 1 của $M = {{ M | tex }}$ được nhân với trước khi bị trừ khỏi hàng 2"
label_l31: "Hệ số nhân $\ell_{31}$: số mà hàng 1 của $M$ được nhân với trước khi bị trừ khỏi hàng 3"
label_M1: "Ma trận $M_1$: $M$ sau cả hai phép trừ, từng phần tử như khi bạn viết trên giấy"
---
## Các cặp điểm ghép của bạn

- Cặp 1: điểm $({{ src[0] | join(", ") }})$ rơi vào $({{ dst[0] | join(", ") }})$.
- Cặp 2: điểm $({{ src[1] | join(", ") }})$ rơi vào $({{ dst[1] | join(", ") }})$.
- Cặp 3: điểm $({{ src[2] | join(", ") }})$ rơi vào $({{ dst[2] | join(", ") }})$.

![Ba điểm của bạn (đen) và chỗ chúng phải rơi vào (xanh lục). Đi theo các mũi tên nét đứt: điểm 1 rơi vào $1'$, điểm 2 vào $2'$, điểm 3 vào $3'$.](figure:your_matches)

Bạn đang tìm một ánh xạ affine (affine map) làm được cả ba:

$$
x' = a\,x + b\,y + c \qquad y' = d\,x + e\,y + f
$$

## Hai hệ phương trình, một ma trận

Thay lần lượt ba cặp điểm ghép (match) vào công thức của $x'$. Mỗi cặp cho một phương trình:

$$
\begin{aligned} {{ left_x[0] }} &= {{ xs[0] }} \\ {{ left_x[1] }} &= {{ xs[1] }} \\ {{ left_x[2] }} &= {{ xs[2] }} \end{aligned}
$$

Làm tương tự với công thức của $y'$:

$$
\begin{aligned} {{ left_y[0] }} &= {{ ys[0] }} \\ {{ left_y[1] }} &= {{ ys[1] }} \\ {{ left_y[2] }} &= {{ ys[2] }} \end{aligned}
$$

Hãy nhìn các ẩn. Ba phương trình đầu chỉ chứa $a$, $b$ và $c$; ba phương trình sau chỉ chứa $d$, $e$ và $f$. Vậy bạn có hai hệ riêng biệt, mỗi hệ ba phương trình. Giờ nhìn các số ở vế trái: chúng giống nhau ở cả hai hệ, vì đó là toạ độ của ba điểm của bạn. Chỉ có vế phải (right-hand side) là khác. Viết bằng một ma trận $M$:

$$
M \begin{bmatrix} a \\ b \\ c \end{bmatrix} = {{ xs | tex }} \qquad M \begin{bmatrix} d \\ e \\ f \end{bmatrix} = {{ ys | tex }} \qquad M = {{ M | tex }}
$$

Hàng $i$ của $M$ là $(x_i, y_i, 1)$: điểm của cặp $i$, kèm một số 1 mang phép dịch. Đây là toạ độ thuần nhất (homogeneous coordinates) của bài *Order of Composition*. Chỗ các điểm rơi vào chỉ xuất hiện ở vế phải.

Vậy phần việc trên $M$ dùng được cho cả hai hệ. Lúc này bạn chỉ làm việc với $M$; vế phải sẽ quay lại sau.

<!-- page -->

## Phép khử

Phép khử (elimination) chỉ dùng một bước, lặp đi lặp lại: trừ một bội của một phương trình khỏi một phương trình khác. Nghiệm vẫn giữ nguyên, và nếu bạn chọn bội cho khéo, một ẩn sẽ biến mất. Hãy nhìn hai phương trình hai ẩn:

$$
2a + b = 7 \qquad 12a + 7b = 45
$$

Phương trình thứ hai có $12a$, gấp 6 lần $2a$ của phương trình thứ nhất. Trừ 6 lần phương trình thứ nhất khỏi phương trình thứ hai, và $a$ biến mất:

$$
(12 - 6 \cdot 2)\,a + (7 - 6 \cdot 1)\,b = 45 - 6 \cdot 7 \qquad \text{tức là} \qquad b = 3
$$

Bước này đi kèm hai tên gọi. Số 2 đứng trước $a$ trong phương trình thứ nhất là **phần tử trụ (pivot)**: số mà bạn chia cho. Số 6 là **hệ số nhân (multiplier)**: phần tử bạn muốn khử, chia cho phần tử trụ, $6 = 12 / 2$.

Trên ma trận của hệ, bước này làm việc với các hàng: $\text{hàng 2} - 6 \cdot \text{hàng 1}$.

![Ví dụ viết thành ma trận. Trái: phần tử trụ (xanh dương) và phần tử cần khử (cam). Phải: sau $\text{hàng 2} - 6 \cdot \text{hàng 1}$ phần tử đó bằng 0. Phần còn lại của hàng 2 cũng đổi: $7 - 6 \cdot 1 = 1$.](figure:example_step)

## Quy ước

Chúng áp dụng cho cả bài.

- Các hàng của $M$ giữ nguyên thứ tự của các cặp điểm ghép. Bạn không bao giờ đổi chỗ hai hàng, và không bao giờ nhân hay chia riêng một hàng cho một số.
- Bước duy nhất là $\text{hàng } i - \ell_{ij} \cdot \text{hàng } j$, với hàng $j$ nằm trên hàng $i$. Kết quả thay cho hàng $i$; hàng $j$ giữ nguyên.
- **Hệ số nhân** $\ell_{ij}$ là số mà hàng $j$ được nhân với trước khi bị *trừ* khỏi hàng $i$. Nó bằng phần tử của hàng $i$ ở cột $j$ chia cho phần tử trụ, tức phần tử của hàng $j$ ở cột $j$. Đọc cả hai từ ma trận như nó đang là vào lúc làm bước đó.

## Nhiệm vụ

Làm bước đầu tiên trên ma trận $M$ của bạn: dùng hàng 1 để khử cột thứ nhất ở bên dưới nó.

![$M$ của bạn: phần tử trụ của bước đầu (xanh dương) và hai phần tử mà nó khử (cam).](figure:your_first_step)

Đó là hai phép trừ: $\text{hàng 2} - \ell_{21} \cdot \text{hàng 1}$ và $\text{hàng 3} - \ell_{31} \cdot \text{hàng 1}$. Gọi ma trận sau cả hai phép trừ là $M_1$.

## Cần nộp

- Hai hệ số nhân, $\ell_{21}$ và $\ell_{31}$. Hệ số nhân có thể âm, và có thể là phân số.
- $M_1$, từng phần tử như khi bạn viết trên giấy: biểu mẫu có ba hàng, mỗi hàng ba ô.
