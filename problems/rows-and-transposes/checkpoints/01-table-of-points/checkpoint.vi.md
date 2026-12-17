---
title: Một bảng điểm
label_Q: "Bảng $Q$ có hàng $i$ là điểm $M p_i$, với $M = {{ M | tex }}$ và các điểm $p_1, p_2, p_3$ nằm trong các hàng của $P = {{ P | tex }}$: mỗi hàng một điểm, $x$ bên trái và $y$ bên phải"
---
Ba điểm của mặt phẳng, lưu theo cách numpy và OpenCV lưu, tạo thành một bảng có ba hàng và hai cột:

$$
P = \begin{bmatrix} x_1 & y_1 \\ x_2 & y_2 \\ x_3 & y_3 \end{bmatrix}
$$

Mỗi hàng là một điểm. Một bảng là một ma trận. Vậy khi bạn đưa mọi điểm của nó qua một ánh xạ (map) cùng một lúc, bạn nhân hai ma trận. Để làm vậy bạn cần hai công cụ mà bài *Where the Basis Lands* chưa dùng.

## Tích của hai ma trận

Hãy nhìn lưới bên dưới. $A$ nằm bên trái, $B$ nằm phía trên, và tích $AB$ của chúng lấp vào góc nơi hai ma trận gặp nhau. Mỗi phần tử của $AB$ đến từ hàng của $A$ bên trái nó và cột của $B$ phía trên nó: bạn lấy tích vô hướng (dot product) của hai thứ đó.

![Tích trong ví dụ bên dưới. Hàng 1 của $A$ (xanh lam) gặp cột 2 của $B$ (cam), và tích vô hướng của chúng là phần tử ở hàng 1, cột 2 của $AB$ (tím).](figure:product_example)

Viết bằng ký hiệu, phần tử của $AB$ ở hàng $i$ và cột $j$ là

$$
(\text{hàng } i \text{ của } A) \cdot (\text{cột } j \text{ của } B)
$$

Đây là toàn bộ ví dụ:

$$
\begin{bmatrix} 1 & 2 \\ 0 & -1 \end{bmatrix} \begin{bmatrix} 3 & 1 \\ 2 & 4 \end{bmatrix} = \begin{bmatrix} 1 \cdot 3 + 2 \cdot 2 & 1 \cdot 1 + 2 \cdot 4 \\ 0 \cdot 3 + (-1) \cdot 2 & 0 \cdot 1 + (-1) \cdot 4 \end{bmatrix} = \begin{bmatrix} 7 & 9 \\ -2 & -4 \end{bmatrix}
$$

Cùng lưới đó còn một cách đọc thứ hai. Cột $j$ của $AB$ là $A$ nhân với cột $j$ của $B$: nếu $B$ có các cột $b_1, \dots, b_k$, thì

$$
AB = \begin{bmatrix} A b_1 & A b_2 & \cdots & A b_k \end{bmatrix}
$$

Ba điều về tích hai ma trận:

- **Kích thước.** Một hàng của thừa số bên trái gặp một cột của thừa số bên phải, nên chúng cần có cùng số phần tử. Một ma trận có $m$ hàng và $n$ cột nhân với một ma trận có $n$ hàng và $k$ cột cho ra $m$ hàng và $k$ cột. Một vectơ là một ma trận có một cột, và $Ax$ chính là tích này.
- **Ý nghĩa.** $(AB)x = A(Bx)$ với mọi vectơ $x$: một ma trận $AB$ làm điều $B$ làm, rồi điều $A$ làm. Trong một tích dài hơn, bạn đặt dấu ngoặc ở đâu cũng được: $(AB)C = A(BC)$.
- **Thứ tự.** Bạn không được đổi chỗ hai thừa số. Hai ma trận ở trên, theo thứ tự ngược lại, cho ra

$$
\begin{bmatrix} 3 & 1 \\ 2 & 4 \end{bmatrix} \begin{bmatrix} 1 & 2 \\ 0 & -1 \end{bmatrix} = \begin{bmatrix} 3 & 5 \\ 2 & 0 \end{bmatrix}
$$

## Phép chuyển vị

**Chuyển vị (transpose)** $A^\top$ của một ma trận $A$ là $A$ với các hàng được viết thành cột: hàng 1 của $A$ trở thành cột 1 của $A^\top$, hàng 2 trở thành cột 2, và cứ thế.

![Hàng thành cột: hàng xanh lam của $A$ là cột xanh lam của $A^\top$, và hàng cam là cột cam.](figure:transpose_example)

$$
\begin{bmatrix} 1 & 2 & 3 \\ 4 & 5 & 6 \end{bmatrix}^\top = \begin{bmatrix} 1 & 4 \\ 2 & 5 \\ 3 & 6 \end{bmatrix}
$$

Phần tử ở hàng $i$, cột $j$ của $A^\top$ là phần tử ở hàng $j$, cột $i$ của $A$. Vậy $m$ hàng và $n$ cột trở thành $n$ hàng và $m$ cột, và nếu chuyển vị hai lần thì bạn lấy lại được $A$.

Một vectơ cột, khi chuyển vị, là một hàng: với $p = \begin{bmatrix} x \\ y \end{bmatrix}$, $p^\top = \begin{bmatrix} x & y \end{bmatrix}$. Vậy hàng $i$ của bảng $P$ là $p_i^\top$: điểm $p_i$, nằm ngang.

Bạn đã gặp một phép chuyển vị rồi, dưới dạng một lỗi. Trong *Where the Basis Lands*, viết các điểm rơi vào ma trận thành hàng cho ra chuyển vị của ma trận đúng, và đó là ma trận của một ánh xạ khác.

<!-- page -->

## Bảng của bạn

$$
M = {{ M | tex }} \qquad P = {{ P | tex }}
$$

$M$ là ma trận của một ánh xạ của mặt phẳng: nó đưa điểm $p$, viết thành cột, tới $Mp$. Các hàng của $P$ là ba điểm $p_1$, $p_2$, $p_3$, mỗi điểm có $x$ bên trái và $y$ bên phải.

![Bảng $P$ của bạn, mỗi hàng một điểm, và ba điểm của nó trên mặt phẳng.](figure:your_table)

## Nhiệm vụ

Đưa mọi điểm của bảng qua ánh xạ. Tính bảng $Q$ mà code giữ sau đó: hàng $i$ của $Q$ là điểm $M p_i$, xếp giống như trong $P$.

## Cần nộp

$Q$, ba hàng, mỗi hàng hai ô: hàng $i$ chứa điểm $M p_i$, với $x$ bên trái và $y$ bên phải.

## Ghi chú

Bạn có thể làm từng điểm một. numpy thì không: nó lấy cả $Q$ từ $P$ bằng một tích của hai ma trận. Hãy tìm ra đó là tích nào trước khi nộp. Trang sau sẽ so sánh.
