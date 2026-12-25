---
title: Một sai số nhỏ
label_dX: "Độ dời của điểm, $\delta X$: điểm tính từ $b + \delta b = {{ k1.came | tex }}$ trừ đi điểm tính từ $b = {{ b | tex }}$, với $A = {{ A | tex }}$. $x$ ở ô trên, $y$ ở ô dưới"
label_rel: "Hai sai số tương đối: $\lVert \delta b \rVert / \lVert b \rVert$ của các số đọc ở ô trên, $\lVert \delta X \rVert / \lVert X \rVert$ của điểm ở ô dưới"
label_kappa: "Số điều kiện $\kappa(A) = \sigma_1 / \sigma_2$ của $A = {{ A | tex }}$"
label_k_normal: "Số điều kiện của $A^\top A$, với cùng ma trận $A$ đó"
---
Hai máy ảnh nhìn điểm của bạn từ trên xuống, và độ phóng (zoom) của chúng khác nhau. Mỗi hàng của $A$ là một máy ảnh. Với điểm của bạn, các máy ảnh chính xác sẽ có số đọc (reading) $b$:

$$
A = {{ A | tex }} \qquad b = {{ b | tex }}
$$

![Hai máy ảnh của bạn: máy ảnh 1 xanh dương, máy ảnh 2 cam. Mỗi đường thẳng chứa những điểm mà máy ảnh của nó sẽ cho đúng số đọc trong $b$. Dấu ở một đầu cho biết máy ảnh đứng ở phía nào.](figure:two_cameras)

Nhưng máy ảnh 1 đọc {{ k1.way[0] }} ${{ k1.off[0] }}$, và máy ảnh 2 đọc {{ k1.way[1] }} ${{ k1.off[1] }}$. Gọi sai số này là $\delta b$. Các số đọc nhận được là

$$
b + \delta b = {{ k1.came | tex }} \qquad \text{với} \qquad \delta b = {{ k1.db | tex }}
$$

Điểm của bạn là $X = A^{-1} b$, nơi hai đường thẳng cắt nhau. Từ các số đọc nhận được, bạn tính ra một điểm hơi lệch: $X + \delta X$.

Sai số bằng 3 làm hỏng một số đọc bằng 10, nhưng gần như không đáng kể với một số đọc bằng 10 000. Vì vậy, hãy so mỗi sai số với thứ mà nó làm sai. **Sai số tương đối (relative error)** của các số đọc và của điểm là

$$
\frac{\lVert \delta b \rVert}{\lVert b \rVert} \qquad \text{và} \qquad \frac{\lVert \delta X \rVert}{\lVert X \rVert}
$$

Hai số này thuộc về riêng sai số này. Ma trận thì có một con số của chính nó, không cần đến số đọc nào. **Số điều kiện (condition number)** của $A$ là trị kỳ dị (singular value) lớn nhất chia cho trị kỳ dị nhỏ nhất của nó:

$$
\kappa(A) = \frac{\sigma_1}{\sigma_2}
$$

## Cần nộp

- $\delta X$, độ dời của điểm: $x$ ở ô trên, $y$ ở ô dưới.
- Hai sai số tương đối: của các số đọc ở ô trên, của điểm ở ô dưới.
- $\kappa(A)$.
- $\kappa(A^\top A)$. Nếu có từ ba máy ảnh trở lên, bạn sẽ dùng bình phương tối thiểu (least squares), và hệ phương trình chuẩn (normal equations) chứa $A^\top A$ ở chỗ của $A$. Vì vậy số điều kiện của nó cũng quan trọng.

Mỗi đáp án là một số nguyên, một phân số hoặc một số thập phân.

<!-- hints -->
Với $\kappa(A^\top A)$: $A^\top A$ làm gì với mỗi $v_i$?
<!-- /hints -->
