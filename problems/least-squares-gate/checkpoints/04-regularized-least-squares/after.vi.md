## Thay đổi nào cũng tác động lên cả hai vế

Cả hai phép khớp đều là bình phương tối thiểu (least squares) thông thường, chỉ cộng thêm vài số hạng vào hệ phương trình chuẩn (normal equations) của khung hình này:

$$
A^\top A = {{ k4.N0 | tex }} \qquad A^\top b = {{ k4.r0 | tex }}
$$

**Trọng số (weight).** Điểm ảnh {{ k4.heavy_no }} được tính {{ k4.times }}, nên số hạng của nó được cộng thêm {{ k4.more_words }}. Gradient của nó là $g = ({{ k4.heavy_g | join(',\\ ') }})$ và $b$ của nó là ${{ k4.heavy_b }}$:

$$
{{ k4.more_g }} = {{ k4.extra | tex }} \qquad {{ k4.more_b }} = {{ k4.extra_r | tex }}
$$

$$
{{ k4.Nw | tex }} f = {{ k4.rw | tex }} \qquad f = {{ k4.flow_w | tex }}
$$

**Hãm (damping).** Số hạng $\lambda\,\lVert f - f_0 \rVert^2$ có tác dụng như thêm hai điểm ảnh nữa, với hai phương trình $u = {{ prior[0] }}$ và $v = {{ prior[1] }}$, mỗi phương trình có trọng số ${{ k4.lam }}$. Chúng cộng $\lambda I$ vào ma trận và $\lambda\,f_0$ vào vế phải:

$$
{{ k4.Nd | tex }} f = {{ k4.rd | tex }} \qquad f = {{ k4.flow_d | tex }}
$$

![Vòng tròn rỗng là luồng khi mọi trọng số bằng 1, và hai chấm xanh lá là hai đáp án của bạn. Trái: khi trọng số tăng mãi, luồng đi theo đường xanh lá tới đường đậm của điểm ảnh {{ k4.heavy_no }}. Phải: khi $\lambda$ tăng mãi, luồng đi tới $f_0$, và bộ theo dõi chỉ còn lặp lại đáp án trước của nó.](figure:two_changes)

Lỗi hay gặp ở đây là thay đổi ma trận mà quên vế phải. Khi đó bạn giải một bài toán khác: bài toán có trọng số nhưng với $b$ của điểm ảnh {{ k4.heavy_no }} bị chia cho ${{ k4.w }}$, hoặc bài toán có hãm nhưng với $f_0 = (0, 0)$.

Nếu checkpoint này khó hơn mức đáng lẽ, bài luyện tập dành cho nó là *When the Data Cannot Decide*.

## Đã xong khối này

Khi bài kiểm tra này được chấp nhận, bạn đã hoàn thành khối *Least squares*.

Khối tiếp theo là *Eigenvalues and eigenvectors*, tức trị riêng và vectơ riêng, bắt đầu với bài *Directions That Stay*. Chỉ từ ma trận $A^\top A$, các trị riêng cho biết một cửa sổ có theo dõi được hay không. *Harris Corner Response* được xây dựng trên ý tưởng đó.
