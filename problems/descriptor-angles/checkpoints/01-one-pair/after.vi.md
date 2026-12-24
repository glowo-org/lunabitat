## Cosin không phụ thuộc độ dài

Độ tương đồng cosin của bạn được tính từ ba tích vô hướng, $q \cdot c_1 = {{ show.dot[0] }}$, $q \cdot q = {{ show.q_norm2 }}$ và $c_1 \cdot c_1 = {{ show.norm2[0] }}$:

$$
\cos\theta = \frac{q \cdot c_1}{\lVert q \rVert \, \lVert c_1 \rVert} = \frac{ {{ show.dot[0] }} }{ {{ show.q_norm }} \cdot {{ show.norm[0] }} } = {{ show.cos1 }}
$$

Giờ hãy kéo $c_1$ dài {{ times_word }}: ${{ times }}c_1 = ({{ scaled | join(", ") }})$. Hướng của nó vẫn như cũ.

![$q$ của bạn với $c_1$ (trái) và với ${{ times }}c_1$ (phải). Hai mũi tên luôn nằm trong một mặt phẳng, dù chúng có bao nhiêu phần tử, và ở đây mặt phẳng đó được đặt phẳng lên trang giấy.](figure:doubled)

- Khoảng cách tới $q$ đổi từ ${{ show.dist[0] }}$ thành ${{ scaled_dist }}$.
- Tích vô hướng với $q$ đổi từ ${{ show.dot[0] }}$ thành ${{ scaled_dot }}$.
- Độ tương đồng cosin vẫn là ${{ show.cos1 }}$.

Vì sao nó không đổi? Tích vô hướng lớn {{ times_word }}, nhưng độ dài ở mẫu số cũng lớn {{ times_word }}:

$$
\frac{ {{ times }} \cdot {{ show.dot[0] }} }{ {{ show.q_norm }} \cdot {{ times }} \cdot {{ show.norm[0] }} } = \frac{ {{ show.dot[0] }} }{ {{ show.q_norm }} \cdot {{ show.norm[0] }} }
$$

Vậy độ tương đồng cosin chỉ so hướng. Nó bằng $1$ khi hai mũi tên cùng hướng, bằng $0$ khi chúng vuông góc (lúc đó tích vô hướng cũng bằng $0$), và bằng $-1$ khi chúng ngược hướng. Còn khoảng cách phụ thuộc vào hướng và cả hai độ dài.

## Tiếp theo

Một chương trình so khớp có nhiều ứng viên để chọn. Theo mỗi thước, ứng viên nào gần nhất?
