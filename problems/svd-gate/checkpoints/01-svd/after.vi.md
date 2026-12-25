## Căn bậc hai của các trị riêng của $A^\top A$

Bình phương độ dài của các số đọc (reading) là một dạng toàn phương (quadratic form) của luồng (flow): $\lVert A\,d \rVert^2 = d^\top (A^\top A)\, d$. Với các luồng đơn vị (unit flow), nó đi từ trị riêng (eigenvalue) nhỏ nhất của $A^\top A$ đến trị riêng lớn nhất.

$$
A^\top A = {{ k1.G | tex }} \qquad {{ k1.poly }} = {{ k1.factored }}
$$

Vậy $\sigma_1 = \sqrt{ {{ k1.l1 }} }{% if k1.s1 != "\\sqrt{" ~ k1.l1 ~ "}" %} = {{ k1.s1 }}{% endif %}$ và $\sigma_2 = \sqrt{ {{ k1.l2 }} }{% if k1.s2 != "\\sqrt{" ~ k1.l2 ~ "}" %} = {{ k1.s2 }}{% endif %}$. Dạng này lớn nhất dọc theo vectơ riêng (eigenvector) ứng với ${{ k1.l1 }}$, tức là $({{ k1.w1 | join(', ') }})$. Đưa nó về vectơ đơn vị:

$$
v_1 = {{ k1.v1 }} \qquad A\,v_1 = {{ k1.a1 }}
$$

![Bắt đầu từ tâm và đi theo hướng của một luồng đơn vị $d$ cho tới khi gặp đường cong. Quãng đường bạn vừa đi là $\lVert A\,d \rVert$, độ dài của các số đọc ứng với luồng đó. Xanh dương: quãng đường dài nhất, $\sigma_1$. Cam: quãng đường ngắn nhất, $\sigma_2$. Hai chấm đen ứng với hai luồng $(1, 0)$ và $(0, 1)$.](figure:every_direction)

Hướng xanh dương là hướng của $v_1$. Hướng cam vuông góc với nó, vì cả hai đều là vectơ riêng của ma trận đối xứng (symmetric matrix) $A^\top A$.

Với bộ theo dõi (tracker), $\sigma_2$ là con số cần để ý. Một cửa sổ dễ bám theo khi ngay cả luồng yếu nhất cũng được nó đọc mạnh.

Lỗi hay gặp ở đây là lấy độ dài các cột của $A$ làm trị kỳ dị (singular value). Hai cột có độ dài ${{ k1.col1 }}{{ k1.col1_dec }}$ và ${{ k1.col2 }}{{ k1.col2_dec }}$, là căn bậc hai của các phần tử trên đường chéo của $A^\top A$. Nhưng mỗi cột chỉ là những gì cửa sổ đọc được với luồng $(1, 0)$ hoặc $(0, 1)$, hai chấm đen trong hình. Đó chỉ là hai hướng trong mọi hướng, nên cả hai độ dài đều nằm giữa $\sigma_2 = {{ k1.s2 }}{{ k1.s2_dec }}$ và $\sigma_1 = {{ k1.s1 }}{{ k1.s1_dec }}$.

Nếu checkpoint này khó hơn mức đáng lẽ, bài luyện tập dành cho nó là *Turn, Stretch, Turn*.

## Tiếp theo

Vẫn cửa sổ đó, và cạnh (edge) gần nó nhất.
