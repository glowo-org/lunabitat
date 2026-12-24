---
title: Bớt màu, giữ độ sáng
label_A: "Ma trận $A$ tác động lên các số RGB của một điểm ảnh, giữ nguyên độ sáng của nó và nhân hai toạ độ sắc độ của nó với ${{ colour.show.s }}$, trong không gian màu có $P = {{ colour.P | tex }}$: từng phần tử như bạn viết trên giấy, phân số gõ như 1/2"
label_out: "$Ay$ với điểm ảnh $y = ({{ colour.y | join(', ') }})$: đỏ ở ô trên, xanh lá ở ô giữa, xanh dương ở ô dưới"
---
Muốn huấn luyện một mạng không phụ thuộc vào màu của bức ảnh đậm hay nhạt, bạn cho nó xem mỗi bức ảnh với màu nhạt hơn và với màu đậm hơn. Độ sáng của từng điểm ảnh phải giữ nguyên.

Trong RGB, điều này khó diễn tả: cả ba số của điểm ảnh đều thay đổi, mỗi số một kiểu. Còn với độ sáng và sắc độ thì chỉ cần một câu: giữ nguyên độ sáng, và nhân cả hai toạ độ sắc độ với một hệ số $s$. Viết thành ma trận:

$$
D = \begin{bmatrix} 1 & 0 & 0 \\ 0 & s & 0 \\ 0 & 0 & s \end{bmatrix}
$$

![Một điểm ảnh có sắc độ được nhân với năm hệ số $s$. Với $s = 1$ không có gì thay đổi, và với $s = 0$ chỉ còn lại màu xám.](figure:saturation_strip)

{% if colour.show.s_negative %}Hệ số âm đưa mọi màu sang phía đối diện của màu xám.{% endif %}

Nhưng $D$ cần độ sáng và sắc độ, còn bức ảnh lại chứa các số RGB. Vậy mỗi điểm ảnh phải được chuyển sang độ sáng và sắc độ, qua $D$, rồi chuyển về RGB. Mỗi bước là một ma trận, nên một ma trận duy nhất làm được cả ba bước, và chương trình chỉ cần tính nó một lần cho cả bức ảnh.

## Hệ số của bạn

Hệ số của bạn là $s = {{ colour.show.s }}$, trong không gian màu của bạn ở checkpoint 1:

$$
P = {{ colour.P | tex }} \qquad P^{-1} = {{ colour.show.T | tex }}
$$

## Nhiệm vụ

1. Viết ma trận $A$ làm cả ba bước cùng lúc: với mọi điểm ảnh có các số RGB là $x$, vectơ $Ax$ chứa các số RGB của điểm ảnh có cùng độ sáng, và có cả hai toạ độ sắc độ được nhân với ${{ colour.show.s }}$.
2. Tính $Ay$ với điểm ảnh $y = ({{ colour.y | join(", ") }})$.

## Cần nộp

- $A$, từng phần tử như bạn viết trên giấy: ba hàng, mỗi hàng ba ô. Gõ phân số như `1/2`.
- $Ay$: đỏ ở ô trên, xanh lá ở ô giữa, xanh dương ở ô dưới.

Cả hai phải chính xác.

<!-- hints -->
Ma trận nào gặp điểm ảnh trước?
<!-- /hints -->

## Ghi chú

Bạn có thể thử lại $A$ của mình. Một điểm ảnh xám không có sắc độ, nên nó phải giữ nguyên: $A$ phải đưa $(1, 1, 1)$ tới chính $(1, 1, 1)$.
