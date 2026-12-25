## Đường thẳng được giữ nguyên

Một mũi tên trên trục có $(R - I)\,v = 0$. Vậy trục là không gian null (null space) của

$$
R - I = \frac{1}{ {{ den }} } {{ sh.M | tex }}
$$

Ở đây phép khử (elimination) để lại một biến tự do (free variable), nên không gian null là một đường thẳng: mọi bội của

$$
v = {{ sh.axis | tex }}
$$

Thử lại: $Rv = \tfrac{1}{ {{ den }} }\,({{ sh.Nv | join(', ') }}) = v$.

![Vẫn hình đó, thêm trục (xanh lá, nét đứt) và một mũi tên dọc theo $v$. Đầu mút của mỗi mũi tên đơn vị đi theo một đường tròn quanh trục, từ mũi tên nét đứt tới mũi tên có màu của nó.](figure:the_axis)

## Góc nằm trong vết

Chọn một cơ sở (basis) hợp với phép quay, gồm ba mũi tên có độ dài 1: mũi tên thứ ba dọc theo trục, hai mũi tên đầu vuông góc với trục và vuông góc với nhau. Mũi tên thứ ba đứng yên, còn hai mũi tên đầu quay một góc $\theta$ trong mặt phẳng của chúng. Vậy trong cơ sở này, ma trận của phép quay là

$$
\begin{bmatrix} \cos\theta & -\sin\theta & 0 \\ \sin\theta & \cos\theta & 0 \\ 0 & 0 & 1 \end{bmatrix}
$$

Vết (trace) của nó là $2\cos\theta + 1$, và $R$ của bạn có cùng vết đó:

$$
2\cos\theta + 1 = \frac{ {{ sh.diagonal_sum }} }{ {{ den }} } = {{ sh.tr }} \quad\Longrightarrow\quad \cos\theta = {{ sh.cos }}
$$

Đó là một phép quay khoảng ${{ sh.degrees }}^\circ$. Trong một phép quay của mặt phẳng, $\cos\theta$ nằm ở góc trên bên trái của ma trận. Trong $R$ của bạn, phần tử đó là ${{ sh.top_left }}$, không phải $\cos\theta$: cơ sở thông thường không hợp với trục của bạn. Vết thì không phụ thuộc vào điều đó.

Trong mặt phẳng vuông góc với trục, mọi mũi tên đều quay cùng một góc, khoảng ${{ sh.degrees }}^\circ$. Vậy không mũi tên nào ở đó còn nằm trên đường thẳng của nó. Một ma trận có thể giữ nguyên ít hướng hơn số hàng của nó: phép biến dạng (warp) của bạn giữ hai hướng, còn phép quay của bạn chỉ giữ trục của nó.

## Luyện gì tiếp theo

Giờ bạn tìm được các trị riêng (eigenvalue) và vectơ riêng (eigenvector) của một ma trận nhỏ, và nói được chúng có nghĩa gì. *Again and Again* đem chúng ra dùng: nó áp dụng một ánh xạ (map) rất nhiều lần. Làm việc đó với chính ma trận thì lâu, còn làm dọc theo các vectơ riêng thì nhanh.
