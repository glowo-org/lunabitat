---
title: "Phép khử: ba cặp điểm khớp, một hàng của phép biến dạng"
label_L: "Ma trận $L$ trong phân tích $K = LU$ của $K = {{ K | tex }}$, có được mà không đổi chỗ hàng nào và không nhân hàng nào với một số: tam giác dưới, có các số 1 trên đường chéo, từng phần tử như khi bạn viết trên giấy"
label_row: "Hàng {{ 'thứ nhất' if which == 'x' else 'thứ hai' }} của phép biến dạng $G$, nghiệm của $K r = {{ rhs | tex }}$: ${{ 'a' if which == 'x' else 'c' }}$ ở ô trên, ${{ 'b' if which == 'x' else 'd' }}$ ở ô giữa, ${{ 't_x' if which == 'x' else 't_y' }}$ ở ô dưới"
---
Một bộ so khớp (matcher) tìm lại được ba điểm của ảnh nguồn trong ảnh đầu ra:

$$
({{ src[0] | join(", ") }}) \longmapsto ({{ dst[0] | join(", ") }}) \qquad ({{ src[1] | join(", ") }}) \longmapsto ({{ dst[1] | join(", ") }}) \qquad ({{ src[2] | join(", ") }}) \longmapsto ({{ dst[2] | join(", ") }})
$$

![Trái: ba điểm nguồn, từ 1 đến 3. Phải: chỗ chúng rơi vào trong ảnh đầu ra, từ 1′ đến 3′. Mỗi hình có tỉ lệ riêng.](figure:your_matches)

Cùng một phép biến dạng affine (affine warp) đưa cả ba điểm đi. Nó đưa điểm $(x, y)$ của ảnh nguồn tới điểm $(x', y')$ của ảnh đầu ra, với

$$
x' = a\,x + b\,y + t_x \qquad y' = c\,x + d\,y + t_y
$$

Sáu số của nó được viết thành một ma trận:

$$
G = \begin{bmatrix} a & b & t_x \\ c & d & t_y \end{bmatrix}
$$

{% if which == "x" -%}
Các giá trị $x'$ của ba cặp điểm khớp cho ba phương trình để tìm hàng thứ nhất của $G$:

$$
K \begin{bmatrix} a \\ b \\ t_x \end{bmatrix} = {{ rhs | tex }} \qquad K = {{ K | tex }}
$$
{%- else -%}
Các giá trị $y'$ của ba cặp điểm khớp cho ba phương trình để tìm hàng thứ hai của $G$:

$$
K \begin{bmatrix} c \\ d \\ t_y \end{bmatrix} = {{ rhs | tex }} \qquad K = {{ K | tex }}
$$
{%- endif %}

Ma trận $K$ viết được thành tích $K = L\,U$ mà **không phải đổi chỗ hàng nào, cũng không phải nhân hàng nào với một số**: $L$ là ma trận tam giác dưới có các số 1 trên đường chéo, còn $U$ là ma trận tam giác trên.

## Cần nộp

- $L$, từng phần tử như khi bạn viết trên giấy. Hãy điền đủ mọi ô, cả các số 0 và số 1. $U$ thì cứ để trên giấy của bạn.
- Hàng {{ "thứ nhất" if which == "x" else "thứ hai" }} của $G$: ${{ "a" if which == "x" else "c" }}$ ở ô trên, ${{ "b" if which == "x" else "d" }}$ ở ô giữa, ${{ "t_x" if which == "x" else "t_y" }}$ ở ô dưới.
