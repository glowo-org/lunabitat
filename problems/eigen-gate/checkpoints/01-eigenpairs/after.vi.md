## Hai đường thẳng được giữ nguyên

Các trị riêng (eigenvalue) là những số $\lambda$ mà $W - \lambda I$ đưa một mũi tên nào đó khác 0 tới vectơ không, nên định thức (determinant) của nó bằng 0:

$$
\det {{ sh.Wl | tex }} = {{ sh.poly }} = {{ sh.factored }}
$$

Vậy $\lambda_1 = {{ sh.l1 }}$ và $\lambda_2 = {{ sh.l2 }}$. Mỗi trị riêng có một đường thẳng gồm các vectơ riêng (eigenvector), đó là không gian null (null space) của $W - \lambda I$:

$$
W - \lambda_1 I = {{ sh.B1 | tex }}: \qquad { {{ sh.eq1 }} } = 0, \qquad v_1 = {{ sh.v1 | tex }}
$$

$$
W - \lambda_2 I = {{ sh.B2 | tex }}: \qquad { {{ sh.eq2 }} } = 0, \qquad v_2 = {{ sh.v2 | tex }}
$$

![Hai đường thẳng mà $W$ giữ nguyên. Hai mũi tên mờ và dày là $v_1$ và $v_2$ trước phép biến dạng. {% if sh.l2 == 1 %}$Wv_1$ nằm trên đường thẳng của $v_1$, còn $v_2$ thì $W$ để nguyên như cũ.{% else %}$Wv_1$ và $Wv_2$ vẫn nằm trên hai đường thẳng đó.{% endif %}](figure:two_lines)

Với bộ theo dõi (tracker), điều này có nghĩa là: một cạnh (edge) của hình ảnh chạy dọc theo $v_1$ thì ở khung hình kế tiếp vẫn chạy dọc theo $v_1$, và dài gấp ${{ sh.l1 }}$ lần. Một cạnh dọc theo $v_2$ cũng vẫn nằm trên đường thẳng của nó{% if sh.l2 == 1 %}, và giữ nguyên độ dài{% elif sh.l2 == -1 %}. Nó giữ nguyên độ dài, nhưng chỉ theo chiều ngược lại{% elif sh.l2 < 0 %}. Nó dài gấp ${{ -sh.l2 }}$ lần và chỉ theo chiều ngược lại{% else %}, và dài gấp ${{ sh.l2 }}$ lần{% endif %}. Mọi cạnh khác đều bị quay đi.

Lỗi hay gặp ở đây là lấy một hàng của $W - \lambda I$ làm vectơ riêng. Hàng $({{ sh.row | join(', ') }})$ của $W - \lambda_1 I$ chỉ chứa hai hệ số của phương trình. Vectơ riêng là nghiệm của phương trình đó, và nó vuông góc với hàng này. Còn chính hàng này thì $W$ đưa tới $({{ sh.row_image | join(', ') }})$, không phải là bội của nó.

Nếu checkpoint này khó hơn mức đáng lẽ, bài luyện tập dành cho nó là *Directions That Stay*.

## Tiếp theo

Một phép biến dạng (warp) khác với cùng hai đường thẳng đó, hết khung hình này đến khung hình khác.
