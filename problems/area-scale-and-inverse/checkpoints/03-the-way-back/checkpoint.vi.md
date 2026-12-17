---
title: Đường quay về
label_inverse: "{% if affine.mode == 'forward' %}Ma trận $N$, hai hàng và ba cột, của ánh xạ đưa mỗi pixel của ảnh ra về chỗ của nó trong ảnh nguồn, cho phép biến dạng $M = {{ affine.G | tex }}${% else %}Ma trận $M$, hai hàng và ba cột, của ánh xạ đưa mỗi điểm của ảnh nguồn tới chỗ của nó trong ảnh ra, cho ma trận của vòng lặp $N = {{ affine.G | tex }}${% endif %}: từng phần tử như khi bạn viết trên giấy"
label_point: "{% if affine.mode == 'forward' %}Điểm của ảnh nguồn mà phép biến dạng đưa tới pixel ra $({{ affine.w | join(', ') }})${% else %}Vị trí trong ảnh ra của điểm mốc nằm ở $({{ affine.w | join(', ') }})$ trong ảnh nguồn{% endif %}: toạ độ $x$ ở ô trên, toạ độ $y$ ở ô dưới"
---
## Phép biến dạng chạy ngược

*Affine Warp* tô ảnh ra của nó từng pixel một. Với mỗi pixel của ảnh ra, nó hỏi pixel đó **đến từ đâu** trong ảnh nguồn (source), và đọc màu ở đó. Sao không đẩy từng pixel của ảnh nguồn tới chỗ mới của nó? Hãy xem chuyện gì xảy ra:

![Một phép biến dạng ví dụ, làm ảnh to ra một chút. Trái: các pixel của ảnh nguồn được đẩy tới ảnh ra (các chấm). Những pixel trắng của ảnh ra không nhận được chấm nào: chúng là lỗ hổng. Phải: mỗi pixel của ảnh ra được kéo về ảnh nguồn (chấm xanh lá). Mỗi chấm rơi vào đâu đó giữa các pixel của ảnh nguồn, và màu của nó được đọc ở đó.](figure:push_or_pull)

Vậy một phép biến dạng được mô tả bằng một ánh xạ, từ ảnh nguồn tới ảnh ra (output), và được tính bằng một ánh xạ khác, từ ảnh ra về ảnh nguồn. Mỗi ánh xạ **hoàn tác** ánh xạ kia.

## Ma trận nghịch đảo

**Ma trận nghịch đảo (inverse)** của một ma trận vuông $A$ là ma trận $A^{-1}$ hoàn tác nó: $A^{-1}(Ax) = x$ với mọi vectơ $x$. Viết gọn trong một dòng,

$$
A^{-1} A = I
$$

trong đó $I$ là ma trận đơn vị, với các số 1 trên đường chéo và các số 0 ở chỗ khác. Với hai hàng và hai cột có một công thức. Đổi chỗ hai phần tử trên đường chéo, đổi dấu hai phần tử còn lại, rồi nhân kết quả với $A$:

$$
\begin{bmatrix} d & -b \\ -c & a \end{bmatrix} \begin{bmatrix} a & b \\ c & d \end{bmatrix} = \begin{bmatrix} ad - bc & 0 \\ 0 & ad - bc \end{bmatrix}
$$

Đó là ma trận đơn vị nhân với định thức của $A$. Chia cho nó, bạn có ma trận nghịch đảo:

$$
A^{-1} = \frac{1}{ad - bc} \begin{bmatrix} d & -b \\ -c & a \end{bmatrix}
$$

Phép chia này hợp lý. $A$ nhân mọi diện tích với $\det A$, nên ánh xạ hoàn tác nó phải chia mọi diện tích cho $\det A$. Một ma trận có định thức bằng 0 không để lại gì để chia, và nó không có ma trận nghịch đảo. Một checkpoint sau nói về ma trận như vậy.

## Một ánh xạ có phép dời

Một phép biến dạng xoay và kéo giãn, và nó còn **dời** (shift) nữa. Như trong *Three Matches, One Affine Map* và *Order of Composition*, một ma trận hai hàng ba cột chứa cả hai phần:

$$
\begin{bmatrix} a & b & t_x \\ c & d & t_y \end{bmatrix} \qquad \text{đưa điểm } z \text{ tới } \quad A z + t \qquad \text{với} \quad A = \begin{bmatrix} a & b \\ c & d \end{bmatrix} \quad t = \begin{bmatrix} t_x \\ t_y \end{bmatrix}
$$

Trước hết khối $A$ tác động lên điểm. Sau đó cột cuối $t$ được cộng vào.

![Một ví dụ trên chữ F (nét đứt): trước hết khối $A$ xoay và phóng to nó (tím nhạt), rồi phép dời $t$ di chuyển kết quả (tím).](figure:block_then_shift)

Ánh xạ hoàn tác việc này cũng cùng loại: một khối và một phép dời của riêng nó. Nên nó cũng là một ma trận hai hàng ba cột.

{% if affine.mode == "forward" -%}
## Phép biến dạng của bạn

Một phép biến dạng đưa mỗi điểm của ảnh nguồn tới chỗ của nó trong ảnh ra bằng ma trận

$$
M = {{ affine.G | tex }}
$$

Vòng lặp tô ảnh ra cần chiều ngược lại: ma trận $N$, hai hàng ba cột, đưa mỗi pixel của ảnh ra về điểm của ảnh nguồn mà nó đến từ đó.

![Trái: một hình vuông 16 × 16 pixel trong ảnh nguồn; các cạnh xuất phát từ gốc toạ độ có màu xanh dương và cam. Phải: chỗ mà $M$ đặt nó trong ảnh ra, và pixel ra $w = ({{ affine.w | join(", ") }})$ của bài. Cả hai đều là màn hình, với $y$ hướng xuống.](figure:your_warp)

## Nhiệm vụ

1. Viết $N$.
2. Vòng lặp đến pixel ra $({{ affine.w | join(", ") }})$. Nó đọc màu tại điểm nào của ảnh nguồn?
{%- else -%}
## Phép biến dạng của bạn

Một thư viện đưa cho bạn ma trận mà vòng lặp biến dạng của nó dùng:

$$
N = {{ affine.G | tex }}
$$

Với mỗi pixel của ảnh ra, $N$ cho điểm của ảnh nguồn nơi vòng lặp đọc màu. Ảnh nguồn của bạn có kèm nhãn, những điểm mốc (keypoint) được đánh dấu bằng tay, và chúng phải di chuyển theo bức ảnh. Việc đó cần chiều ngược lại: ma trận $M$, hai hàng ba cột, đưa mỗi điểm của ảnh nguồn tới chỗ của nó trong ảnh ra.

![Trái: một hình vuông 16 × 16 pixel trong ảnh ra; các cạnh xuất phát từ gốc toạ độ có màu xanh dương và cam. Phải: các điểm của ảnh nguồn mà $N$ đọc cho nó, và điểm mốc $w = ({{ affine.w | join(", ") }})$ của bài. Cả hai đều là màn hình, với $y$ hướng xuống.](figure:your_warp)

## Nhiệm vụ

1. Viết $M$.
2. Một điểm mốc nằm ở $({{ affine.w | join(", ") }})$ trong ảnh nguồn. Nó nằm ở đâu trong ảnh ra?
{%- endif %}

## Cần nộp

- ${{ "N" if affine.mode == "forward" else "M" }}$, từng phần tử như khi bạn viết trên giấy: biểu mẫu có hai hàng, mỗi hàng ba ô.
- Điểm: toạ độ $x$ ở ô trên, toạ độ $y$ ở ô dưới.

Ở đây không có gì phụ thuộc vào chiều của trục $y$.

## Ghi chú

Một ánh xạ gồm hai bước được hoàn tác từng bước một. Hãy nghĩ xem bạn hoàn tác bước nào trước.
