## Vuông góc với cả hai

$T$ đối xứng (symmetric), và $q_3$ ứng với một trị riêng (eigenvalue) khác với trị riêng của $q_1$ và của $q_2$. Vì vậy nó vuông góc với cả hai, và trong không gian chỉ có một đường thẳng vuông góc với cả hai. [Tích có hướng (cross product)](concept:cross-product) tìm ra đường thẳng đó. Có thể bỏ thừa số $\tfrac13$ ra ngoài, vì độ dài nào cũng được:

$$
{{ u1 | tex }} \times {{ u2 | tex }} = {{ cross | tex }} = {{ cross_k }} {{ u3 | tex }}
$$

Bạn không cần định thức nào có $\lambda$ bên trong, và cũng không cần phép khử. Sau đó, mỗi trị riêng chỉ tốn một phép nhân. Đây là trị riêng thứ ba:

$$
T {{ u3 | tex }} = {{ Tu3 | tex }} = {{ tl3 }} {{ u3 | tex }}, \qquad \lambda_3 = {{ tl3 }}
$$

Tương tự, $T q_1 = {{ tl1 }}\, q_1$ và $T q_2 = {{ tl2 }}\, q_2$. Bạn có thể thử lại cả ba cùng một lúc. Với ma trận ba hàng cũng vậy, tổng các trị riêng bằng vết (trace), tức tổng các phần tử trên đường chéo: ${{ trace_T }} = {{ tl1 }} + {{ tl2 }} + {{ tl3 }}$.

## Vì sao đây là luồng

Một điểm ảnh chuyển động theo luồng (flow) thì giữ nguyên độ sáng, và khi đó $I_x\,u + I_y\,v + I_t = 0$. Đây là phương trình của *Lucas–Kanade Flow*, và nó là một tích vô hướng (dot product): $(I_x, I_y, I_t) \cdot (u, v, 1) = 0$. Nếu mọi điểm ảnh của cửa sổ đều thoả mãn nó một cách chính xác, $G$ sẽ đưa $(u, v, 1)$ tới vectơ không, và $T = G^\top G$ cũng vậy: luồng sẽ là một vectơ riêng (eigenvector) ứng với trị riêng 0.

Trong video thật, các điểm ảnh không khớp với nhau một cách chính xác. Trị riêng cho biết chúng lệch bao nhiêu: với một vectơ riêng đơn vị $q$, bình phương của tất cả các tích vô hướng $(I_x, I_y, I_t) \cdot q$ cộng lại bằng $\lVert Gq \rVert^2 = q \cdot (Tq) = \lambda$. Vậy trong ba hướng của bạn, các điểm ảnh khớp với $q_3$ nhất: ${{ tl3 }}$, so với ${{ tl1 }}$ và ${{ tl2 }}$. Nhân nó với một số để phần tử cuối bằng 1, bạn được

$$
{{ third_scale }} {{ u3 | tex }} = {{ uv1_tex }}, \qquad \text{nên} \quad (u, v) = \left({{ flow_tex | join(',\\ ') }}\right)
$$

![$q_1$, $q_2$ của bạn và đường thẳng của $q_3$ (xanh lá). Nó cắt khung hình tiếp theo tại chấm xanh lá, điểm $(u, v, 1)$. Mũi tên đậm nằm trong khung hình đó, đi từ tâm tới chấm: nó chính là luồng.](figure:third_direction)

*Lucas–Kanade Flow* đọc cùng ma trận $T$ này theo một cách khác: nó dùng bình phương tối thiểu (least squares), và coi như chỉ $I_t$ có sai số. Khi mọi điểm ảnh khớp với nhau, cả hai cách cho cùng một luồng. Ở đây chúng không khớp, nên cách đó sẽ cho một luồng khác.

## Lỗi hay gặp

Luồng không phải là hai phần tử đầu của $q_3$ khi vừa tính xong. Một hướng trong không gian $(x, y, t)$ không có độ dài của riêng nó. Luồng là chuyển động trong một khung hình, nên phần tử cuối phải bằng 1: hãy chia cho nó.

## Tiếp theo

Quay lại với ảnh đơn. Một bộ phát hiện (detector) đọc hai trị riêng, rồi quyết định cửa sổ có đáng để bám theo hay không.
