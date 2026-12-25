## Trường hợp xấu nhất

$$
X = A^{-1} b = {{ k1.X | tex }}, \qquad \delta X = A^{-1}\,\delta b = {{ k1.dX | tex }}
$$

Tính theo độ dài, sai số bằng ${{ k1.rel_b }}$ của các số đọc (reading), và độ dời bằng ${{ k1.rel_x }}$ của điểm. Chia số thứ hai cho số thứ nhất: việc giải hệ đã làm sai số **lớn lên** ${{ k1.kappa }}$ lần. Giờ đến số điều kiện (condition number):

$$
A^\top A = {{ k1.G | tex }}, \qquad \sigma_1 = \sqrt{ {{ k1.l1 }} } = {{ k1.s1 }}, \quad \sigma_2 = \sqrt{ {{ k1.l2 }} } = {{ k1.s2 }}, \qquad \kappa(A) = {{ k1.kappa }}
$$

Đó là cùng một con số. Các số đọc và sai số của bạn đã được chọn để thành trường hợp xấu nhất: với hai máy ảnh này, không sai số nào có thể lớn lên nhiều hơn.

Lý do như sau. Nhớ lại $A v_i = \sigma_i u_i$, và đọc nó theo chiều ngược lại: $A^{-1} u_i = v_i / \sigma_i$. Vậy việc giải hệ chia phần của các số đọc dọc theo $u_1$ cho $\sigma_1$, và phần dọc theo $u_2$ cho $\sigma_2$.

![Trái: các số đọc chính xác $b$ và sai số của bạn (đỏ). Đường tròn xám chứa mọi sai số có cùng độ dài. Phải: điểm $X$ của bạn và độ dời của nó (đỏ). Việc giải hệ đưa đường tròn thành hình elip xám. Hai mũi tên được vẽ dài bằng nhau để bạn so sánh: dọc theo $X$, hình elip rộng bằng đường tròn, còn theo hướng vuông góc với $X$, nó rộng gấp ${{ k1.kappa }}$ lần. Sai số của bạn đi tới đầu xa nhất của nó. Xanh lá: điểm tính được từ các số đọc nhận được.](figure:error_ellipse)

$b$ của bạn nằm dọc theo $u_1 = {{ k1.u1 }}$. Việc giải hệ chia nó cho số lớn $\sigma_1 = {{ k1.s1 }}$, nên $X$ ngắn hết mức có thể với các số đọc có độ dài này. $\delta b$ của bạn nằm dọc theo $u_2 = {{ k1.u2 }}$. Việc giải hệ chỉ chia nó cho số nhỏ $\sigma_2 = {{ k1.s2 }}$, nên $\delta X$ dài hết mức có thể với một sai số có độ dài này. Điểm thì ngắn mà độ dời thì dài: không gì xấu hơn thế. Nếu quay chính sai số đó về dọc theo $u_1$ thì nó không lớn lên chút nào: nó bị chia cho $\sigma_1$, giống như các số đọc của bạn. Với mọi số đọc và mọi sai số,

$$
\frac{\lVert \delta X \rVert}{\lVert X \rVert} \;\le\; \kappa(A)\,\frac{\lVert \delta b \rVert}{\lVert b \rVert}
$$

## $A^\top A$ bình phương con số đó

$A^\top A$ đối xứng, và các trị riêng (eigenvalue) ${{ k1.l1 }}$ và ${{ k1.l2 }}$ của nó đều dương, nên chúng cũng là các trị kỳ dị (singular value) của nó. Tỉ số của chúng là $\kappa(A^\top A) = \kappa(A)^2 = {{ k1.k2 }}$. Đó là lý do *A Fit That Must Not Square* tránh hệ phương trình chuẩn (normal equations): ở bậc 10, ma trận của bài đó có số điều kiện khoảng $2 \cdot 10^7$, còn $A^\top A$ thì khoảng $5 \cdot 10^{14}$.

## Không phải định thức

"Định thức (determinant) gần 0 nghĩa là ma trận gần suy biến (singular), vậy đó là ma trận xấu." Nghe thì đúng, nhưng đó là một lỗi hay gặp. Định thức đo diện tích. Cho cả hai máy ảnh thu nhỏ một trăm lần: $A$ trở thành $\frac{1}{100} A$, độ lớn của định thức giảm từ ${{ k1.det }}$ xuống ${{ k1.det_small }}$, còn $\kappa$ vẫn là ${{ k1.kappa }}$, vì hai trị kỳ dị cùng nhỏ đi như nhau.

## Tiếp theo

Hai máy ảnh của bạn khác nhau cả ở độ phóng (zoom) lẫn ở hướng nhìn. Ở bước tiếp theo, các độ phóng bằng nhau, và chỉ còn lại hướng nhìn.
