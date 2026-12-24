## Trọng số có mặt trong cả hai tổng

Số hạng của điểm ảnh {{ k1.heavy_no }} được cộng {{ k1.times }}, ở cả hai vế. Chẳng hạn, phần tử trên cùng bên trái là tổng ${{ k1.n11_work }} = {{ k1.N[0][0] }}$. Tất cả gộp lại:

$$
A^\top W A = {{ k1.N | tex }} \qquad A^\top W b = {{ k1.r | tex }} \qquad f = {{ k1.flow | tex }}
$$

![Lại là cửa sổ của bạn. Vòng tròn rỗng xanh lá là luồng khi mọi trọng số bằng 1, chấm xanh lá là luồng của bạn. Đường xanh lá cho thấy luồng khi trọng số của điểm ảnh {{ k1.heavy_no }} tăng mãi từ 1: nó kết thúc trên đường đậm, ở vòng tròn rỗng màu xám.](figure:corner_pull)

Trọng số (weight) kéo luồng (flow) từ ${{ k1.plain_pair }}$ về phía đường thẳng của điểm ảnh {{ k1.heavy_no }}. Khi mọi trọng số bằng 1, phần dư (leftover) của điểm ảnh đó là ${{ k1.heavy_left_plain }}$, còn bây giờ là ${{ k1.heavy_left_weighted }}$. Đổi lại, hai điểm ảnh kia tính chung thì khớp kém hơn.

Lỗi hay gặp là chỉ đặt trọng số ở một vế. $A^\top W A\,f = A^\top b$ là phép khớp của một cửa sổ khác, trong đó $b$ của điểm ảnh {{ k1.heavy_no }} bị chia cho ${{ k1.w }}$. Với các số của bạn, nó cho {{ k1.one_side_flow }}.

## Cũng trọng số đó, bằng cách nhân cả hàng

Hãy nhân cả hai vế phương trình của một điểm ảnh với một số $s$. Đường thẳng của nó vẫn ở nguyên chỗ cũ, nhưng phần dư của nó lớn gấp $s$ lần, và bình phương phần dư lớn gấp $s^2$ lần. Vậy một hàng được nhân với $s$ thì có trọng số $s^2$. Để điểm ảnh {{ k1.heavy_no }} có trọng số ${{ k1.w }}$, hãy nhân hàng của nó với ${{ k1.root }}$, đừng nhân với ${{ k1.w }}$.

Code làm theo cách này: nó đưa các hàng đã nhân cho một hàm giải bình phương tối thiểu (least squares) thông thường, chẳng hạn `np.linalg.lstsq`.

## Tiếp theo

Ba đường thẳng của bạn cắt nhau, và trọng số chỉ phải dàn xếp một bất đồng nhỏ. Cửa sổ tiếp theo nằm trên một cạnh (edge) thẳng. Các đường thẳng của nó không hề cắt nhau.
