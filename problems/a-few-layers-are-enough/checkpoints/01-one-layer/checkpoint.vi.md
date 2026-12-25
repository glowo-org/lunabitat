---
title: Một lớp
label_col: "Cột $c$ sao cho $A = c\,r^\top$, với $A = {{ stripes.A | tex }}$ và $c_1 = {{ stripes.top }}$: ba phần tử của nó, $c_1$ ở ô trên cùng"
label_row: "Hàng $r^\top$: ba phần tử của nó, từ trái sang phải"
---
Hãy bắt đầu với một mảnh ảnh (patch) chỉ gồm một lớp (layer), và tìm cột và hàng tạo nên nó.

**Một cột nhân một hàng.** Lấy một cột $c$ có $m$ phần tử và một hàng $r^\top$ có $n$ phần tử. Tích $c\,r^\top$ của chúng, theo đúng thứ tự này, là tích ngoài (outer product) trong bài *Two Stretches at Right Angles*: một bảng có $m$ hàng và $n$ cột. Phần tử của nó ở hàng $i$, cột $j$ là $c_i\,r_j$:

$$
\begin{bmatrix} 2 \\ 5 \end{bmatrix} \begin{bmatrix} 1 & 0 & 7 \end{bmatrix} = \begin{bmatrix} 2 & 0 & 14 \\ 5 & 0 & 35 \end{bmatrix}
$$

## Mảnh ảnh của bạn

Đây là một mảnh ảnh chụp tấm vải kẻ sọc, có ba hàng, mỗi hàng ba điểm ảnh. Các sọc giống nhau ở mọi hàng. Tấm vải có nếp gấp, nên ánh sáng thay đổi từ hàng này sang hàng khác.

$$
A = {{ stripes.A | tex }}
$$

![Mảnh ảnh của bạn. Số càng lớn thì điểm ảnh càng sáng.](figure:striped_patch)

Mảnh ảnh này là một lớp: $A = c\,r^\top$. Hàng $r^\top$ chứa các sọc, còn cột $c$ chứa ánh sáng của từng hàng điểm ảnh.

Có nhiều cặp cho ra cùng một mảnh ảnh: nhân đôi $c$ và chia đôi $r$ thì không điểm ảnh nào thay đổi. Vì vậy một con số được cho sẵn. Ánh sáng của hàng trên cùng là $c_1 = {{ stripes.top }}$.

## Cần nộp

- $c$: ba phần tử của nó, từ trên xuống dưới. Phần tử trên cùng là ${{ stripes.top }}$.
- $r^\top$: ba phần tử của nó, từ trái sang phải.

Với $c_1 = {{ stripes.top }}$, chỉ một cặp được chấp nhận.
