---
title: Bớt màu, giữ độ sáng
label_A: "Ma trận $A$ tác động lên các số RGB của một điểm ảnh, giữ nguyên độ sáng của nó và nhân hai toạ độ sắc độ của nó với ${{ colour.show.s }}$, trong không gian màu có $P = {{ colour.P | tex }}$: từng phần tử như bạn viết trên giấy, phân số gõ như 1/2"
label_out: "$Ay$ với điểm ảnh $y = ({{ colour.y | join(', ') }})$: đỏ ở ô trên, xanh lục ở ô giữa, xanh lam ở ô dưới"
---
Từ checkpoint 1, bạn đã có không gian màu của mình và ma trận dẫn vào đó:

$$
P = {{ colour.P | tex }} \qquad P^{-1} = {{ colour.show.T | tex }}
$$

## Một thay đổi đơn giản trong đúng cơ sở

Để huấn luyện một mạng không phụ thuộc vào việc màu của một bức ảnh đậm hay nhạt, bạn cho nó xem mỗi bức ảnh với màu đậm hơn và với màu nhạt hơn. Đó là phần độ bão hoà (saturation) của `ColorJitter` trong torchvision. Độ sáng của từng điểm ảnh phải giữ nguyên.

Trong RGB, điều này khó nói: cả ba số của một điểm ảnh đều thay đổi, mỗi số một kiểu. Trong độ sáng và sắc độ, nó chỉ là một câu. Giữ nguyên độ sáng, và nhân cả hai toạ độ sắc độ với một hệ số $s$:

$$
\begin{bmatrix} c_1 \\ c_2 \\ c_3 \end{bmatrix} \ \longmapsto\ \begin{bmatrix} c_1 \\ s\,c_2 \\ s\,c_3 \end{bmatrix} \qquad \text{ma trận} \quad D = \begin{bmatrix} 1 & 0 & 0 \\ 0 & s & 0 \\ 0 & 0 & s \end{bmatrix}
$$

![Một điểm ảnh với sắc độ được nhân với năm hệ số $s$, trong YCoCg. Với $s = 1$ không có gì thay đổi, và với $s = 0$ chỉ còn lại màu xám.](figure:saturation_strip)

Một hệ số giữa 0 và 1 làm màu nhạt đi, và một hệ số lớn hơn 1 làm màu đậm lên. Một hệ số âm đưa mọi màu sang phía đối diện qua màu xám.

## Điểm ảnh của bạn ở dạng RGB

$D$ thì đơn giản, nhưng bạn không thể áp nó lên một bức ảnh. Bức ảnh chứa các số RGB, còn $D$ chờ độ sáng và sắc độ. Vậy mỗi điểm ảnh đi qua ba bước:

1. chuyển các số RGB của nó sang độ sáng và sắc độ;
2. áp dụng $D$;
3. chuyển kết quả trở lại RGB.

Lấy điểm ảnh $(7, 6, 1)$ của checkpoint 1 trong YCoCg, với $s = 0$. Toạ độ của nó là $(5, 3, 1)$. $D$ biến chúng thành $(5, 0, 0)$. Trở lại RGB, đó là $5\,p_1 = (5, 5, 5)$: màu xám có cùng độ sáng.

Mỗi bước là một ma trận, nên cả ba bước gộp lại là một ma trận. Ma trận đó tác động thẳng lên các số RGB, và một chương trình chỉ cần tính nó một lần cho cả bức ảnh.

## Nhiệm vụ

Hệ số của bạn là $s = {{ colour.show.s }}$, trong không gian màu của bạn.

![Điểm ảnh $y$ của bạn. Ô vuông cho thấy màu của nó, và các thanh là ba con số của nó.](figure:second_pixel)

1. Viết ma trận $A$ làm cả ba bước một lúc: với mọi điểm ảnh có các số RGB $x$, vectơ $Ax$ chứa các số RGB của điểm ảnh có cùng độ sáng và có cả hai toạ độ sắc độ được nhân với ${{ colour.show.s }}$.
2. Tính $Ay$ với điểm ảnh $y = ({{ colour.y | join(", ") }})$.

## Cần nộp

- $A$, từng phần tử như bạn viết trên giấy: ba hàng, mỗi hàng ba ô. Gõ phân số như `1/2`.
- $Ay$: đỏ ở ô trên, xanh lục ở ô giữa, xanh lam ở ô dưới.

Cả hai phải chính xác.

## Ghi chú

Đây là một phép thử cho $A$ của bạn. Một điểm ảnh xám không có sắc độ, nên không có gì ở nó được phép thay đổi: $A$ phải đưa $(1, 1, 1)$ về $(1, 1, 1)$. Hãy nghĩ xem điều đó nói gì về các hàng của $A$.
