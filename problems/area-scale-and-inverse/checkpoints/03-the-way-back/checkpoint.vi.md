---
title: Đường quay về
label_inverse: "{% if affine.mode == 'forward' %}Ma trận $N$, hai hàng và ba cột, của ánh xạ đưa mỗi điểm ảnh của ảnh ra về chỗ của nó trong ảnh nguồn, cho phép biến dạng $M = {{ affine.G | tex }}${% else %}Ma trận $M$, hai hàng và ba cột, của ánh xạ đưa mỗi điểm của ảnh nguồn tới chỗ của nó trong ảnh ra, cho ma trận của vòng lặp $N = {{ affine.G | tex }}${% endif %}: từng phần tử như khi bạn viết trên giấy"
label_point: "{% if affine.mode == 'forward' %}Điểm của ảnh nguồn mà phép biến dạng đưa tới điểm ảnh $({{ affine.w | join(', ') }})$ của ảnh ra{% else %}Vị trí trong ảnh ra của điểm mốc nằm ở $({{ affine.w | join(', ') }})$ trong ảnh nguồn{% endif %}: toạ độ $x$ ở ô trên, toạ độ $y$ ở ô dưới"
---
Một phép biến dạng được mô tả bằng một ánh xạ, nhưng được tính bằng một ánh xạ khác, ánh xạ **hoàn tác** nó. Ở đây bạn viết ra ánh xạ thứ hai đó.

## Nghịch đảo của một ma trận

**Ma trận nghịch đảo (inverse)** của một ma trận vuông $A$ là ma trận $A^{-1}$ hoàn tác nó: $A^{-1} A = I$, ma trận đơn vị, nên ${A^{-1}(Ax) = x}$ với mọi vectơ $x$. Với hai hàng và hai cột, có sẵn một công thức. Đổi chỗ hai phần tử trên đường chéo, đổi dấu hai phần tử còn lại, rồi nhân kết quả với $A$:

$$
\begin{bmatrix} d & -b \\ -c & a \end{bmatrix} \begin{bmatrix} a & b \\ c & d \end{bmatrix} = \begin{bmatrix} ad - bc & 0 \\ 0 & ad - bc \end{bmatrix}
$$

Đó là ma trận đơn vị nhân với định thức của $A$. Chia cho định thức, bạn có ma trận nghịch đảo:

$$
A^{-1} = \frac{1}{ad - bc} \begin{bmatrix} d & -b \\ -c & a \end{bmatrix}
$$

Phép chia này có lý do của nó: $A$ nhân mọi diện tích với $\det A$, nên ánh xạ hoàn tác nó phải chia mọi diện tích cho $\det A$. Khi định thức bằng 0, công thức phải chia cho 0, và $A$ không có ma trận nghịch đảo.

## Ánh xạ có thêm phép dịch

Một phép biến dạng còn **dời** (shift) bức ảnh, nên ma trận của nó có thêm cột thứ ba:

$$
\begin{bmatrix} a & b & t_x \\ c & d & t_y \end{bmatrix} \quad \text{đưa điểm } z \text{ tới } A z + t, \qquad A = \begin{bmatrix} a & b \\ c & d \end{bmatrix} \quad t = \begin{bmatrix} t_x \\ t_y \end{bmatrix}
$$

Ánh xạ hoàn tác nó cũng thuộc loại này, nên cũng là một ma trận hai hàng ba cột.

{% if affine.mode == "forward" -%}
## Phép biến dạng của bạn

Một phép biến dạng đưa mỗi điểm của ảnh nguồn (source) tới chỗ của nó trong ảnh ra (output) bằng ma trận

$$
M = {{ affine.G | tex }}
$$

Vòng lặp tô ảnh ra cần chiều ngược lại: ma trận $N$ đưa mỗi điểm ảnh của ảnh ra về đúng điểm xuất phát của nó trong ảnh nguồn.

![Trái: một hình vuông 16 × 16 điểm ảnh trong ảnh nguồn; hai cạnh xuất phát từ gốc toạ độ có màu xanh dương và cam. Phải: chỗ mà $M$ đặt nó trong ảnh ra, và điểm ảnh $w$ của đề. Cả hai đều là màn hình, với $y$ hướng xuống.](figure:your_warp)

## Nhiệm vụ

1. Viết $N$.
2. Vòng lặp tới điểm ảnh $w = ({{ affine.w | join(", ") }})$ của ảnh ra. Nó đọc màu tại điểm nào của ảnh nguồn?
{%- else -%}
## Phép biến dạng của bạn

Một thư viện đưa cho bạn ma trận mà vòng lặp biến dạng ảnh của nó dùng:

$$
N = {{ affine.G | tex }}
$$

Với mỗi điểm ảnh của ảnh ra (output), $N$ cho biết vòng lặp đọc màu tại điểm nào của ảnh nguồn (source). Ảnh nguồn của bạn có kèm nhãn, là những điểm mốc (keypoint) được đánh dấu bằng tay, và chúng phải di chuyển theo bức ảnh. Việc đó cần chiều ngược lại: ma trận $M$ đưa mỗi điểm của ảnh nguồn tới chỗ của nó trong ảnh ra.

![Trái: một hình vuông 16 × 16 điểm ảnh trong ảnh ra; hai cạnh xuất phát từ gốc toạ độ có màu xanh dương và cam. Phải: các điểm của ảnh nguồn mà $N$ đọc cho hình vuông đó, và điểm mốc $w$ của đề. Cả hai đều là màn hình, với $y$ hướng xuống.](figure:your_warp)

## Nhiệm vụ

1. Viết $M$.
2. Một điểm mốc nằm ở $w = ({{ affine.w | join(", ") }})$ trong ảnh nguồn. Nó nằm ở đâu trong ảnh ra?
{%- endif %}

## Cần nộp

- ${{ "N" if affine.mode == "forward" else "M" }}$, từng phần tử như khi bạn viết trên giấy: biểu mẫu có hai hàng, mỗi hàng ba ô.
- Điểm cần tìm: toạ độ $x$ ở ô trên, toạ độ $y$ ở ô dưới.

Ở đây không có gì phụ thuộc vào chiều của trục $y$.

<!-- hints -->
$w = Az + t$: làm sao để chỉ còn $z$ ở một vế?

<!-- hint -->
Khai triển ra: cột thứ ba là gì?
<!-- /hints -->
