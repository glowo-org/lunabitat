---
title: "Phép khử: ba cặp điểm khớp, một hàng của phép biến dạng"
label_L: "Ma trận $L$ trong phân tích $K = LU$ của $K = {{ K | tex }}$, làm mà không đổi chỗ và không nhân lại hàng nào: tam giác dưới, có các số 1 trên đường chéo, điền từng phần tử như khi bạn viết trên giấy"
label_row: "Hàng {{ 'thứ nhất' if which == 'x' else 'thứ hai' }} của phép biến dạng $G$, nghiệm của $K r = {{ rhs | tex }}$: ${{ 'a' if which == 'x' else 'c' }}$ ở ô trên, ${{ 'b' if which == 'x' else 'd' }}$ ở ô giữa, ${{ 't_x' if which == 'x' else 't_y' }}$ ở ô dưới"
---
Một bộ so khớp (matcher) đã tìm lại được ba điểm của một ảnh nguồn trong một ảnh đầu ra. Đây là ba cặp điểm khớp (match), theo thứ tự 1, 2, 3:

$$
({{ src[0] | join(", ") }}) \longmapsto ({{ dst[0] | join(", ") }}) \qquad ({{ src[1] | join(", ") }}) \longmapsto ({{ dst[1] | join(", ") }}) \qquad ({{ src[2] | join(", ") }}) \longmapsto ({{ dst[2] | join(", ") }})
$$

![Bên trái: ba điểm nguồn, từ 1 đến 3. Bên phải: các điểm mà chúng rơi vào trong ảnh đầu ra, từ 1′ đến 3′. Mỗi hình có tỉ lệ riêng.](figure:your_matches)

Một phép biến dạng affine (affine warp) thực hiện cả ba bước dời đó. Nó đưa điểm $(x, y)$ của ảnh nguồn tới điểm $(x', y')$ của ảnh đầu ra, với

$$
x' = a\,x + b\,y + t_x \qquad y' = c\,x + d\,y + t_y
$$

và giữ sáu con số của nó trong một ma trận hai hàng, ba cột:

$$
G = \begin{bmatrix} a & b & t_x \\ c & d & t_y \end{bmatrix}
$$

## Hệ phương trình

{% if which == "x" -%}
Các $x'$ của ba cặp điểm khớp cho ba phương trình cho hàng thứ nhất của $G$:

$$
K \begin{bmatrix} a \\ b \\ t_x \end{bmatrix} = {{ rhs | tex }} \qquad K = {{ K | tex }}
$$
{%- else -%}
Các $y'$ của ba cặp điểm khớp cho ba phương trình cho hàng thứ hai của $G$:

$$
K \begin{bmatrix} c \\ d \\ t_y \end{bmatrix} = {{ rhs | tex }} \qquad K = {{ K | tex }}
$$
{%- endif %}

Hàng $i$ của $K$ là $(x_i, y_i, 1)$: điểm nguồn của cặp $i$, rồi đến số 1.

## Quy ước

Khử (elimination) trong $K$ **không đổi chỗ hàng nào và không nhân lại hàng nào**. Bước duy nhất được làm là lấy một hàng phía dưới trừ đi một bội của một hàng phía trên nó. Cách làm đó viết $K$ thành một tích

$$
K = L\,U
$$

trong đó $L$ là ma trận tam giác dưới có các số 1 trên đường chéo, còn $U$ là ma trận tam giác trên. Trên đường đi, không phần tử trụ (pivot) nào bằng 0.

## Nộp gì

- $L$, từng phần tử như khi bạn viết trên giấy: biểu mẫu có ba hàng, mỗi hàng ba ô. Điền đủ mọi ô, cả số 0 và số 1. $U$ chỉ để trên giấy của bạn.
- Hàng {{ "thứ nhất" if which == "x" else "thứ hai" }} của $G$: ${{ "a" if which == "x" else "c" }}$ ở ô trên, ${{ "b" if which == "x" else "d" }}$ ở ô giữa, ${{ "t_x" if which == "x" else "t_y" }}$ ở ô dưới.
