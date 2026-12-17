## Giữ một phần, lật phần kia

![$v$ của bạn và ảnh đối xứng $m$ của nó (xanh mòng két). Cái bóng $p$ ở nguyên chỗ; phần còn lại $r$ lật thành $-r$ (nét đứt).{% if dim == 3 %} Đây là mặt phẳng chứa $v$ và $d$.{% endif %}{% if short_mirror %} Ở đây $p$ rất ngắn: $v$ gần như vuông góc với $d$.{% endif %}](figure:mirrored)

Hãy nhìn hai phần của $v$. Tấm gương giữ nguyên cái bóng $p$, vì $p$ nằm trên đường thẳng. Nó lật phần còn lại $r$ thành $-r$, ở phía bên kia đường thẳng:

$$
m = p - r = 2p - v = 2\,\frac{v \cdot d}{d \cdot d}\, d - v = {{ mirror | tex }}
$$

$p$ và $r$ vuông góc với nhau, nên $\lVert m \rVert^2 = \lVert p \rVert^2 + \lVert r \rVert^2 = \lVert v \rVert^2$. Phép đối xứng không thay đổi độ dài: $m$ của bạn dài bằng $v$.

## Điểm

Với điểm cũng vậy, sau khi dời đường thẳng về gốc toạ độ. Chân ${{ foot_name }}$ của đường vuông góc hạ từ ${{ X_name }}$ đóng vai trò của $p$. Ảnh nằm phía sau chân đúng bằng khoảng ${{ X_name }}$ nằm phía trước:

$$
{{ X_name }}' = {{ foot_name }} - ({{ X_name }} - {{ foot_name }}) = 2{{ foot_name }} - {{ X_name }}, \qquad {{ foot_name }} = A + k\,e, \qquad k = \frac{({{ X_name }} - A) \cdot e}{e \cdot e}
$$

Ở đây $e = B - A = {{ e | tex }}$ và $k = {{ k_tex }}$, nên ${{ foot_name }} = ({{ foot_X | join(', ') }})$ và ${{ X_name }}' = ({{ image_X | join(', ') }})$.{% if mode == "forward" %} Bạn đã gặp chân này trên đường tìm khoảng cách.{% else %} Với $Q$ ở checkpoint 2, chân $F$ đã được cho, và ảnh của nó là $2F - Q$, không cần chiếu gì cả.{% endif %}

![Đường thẳng qua $A$ và $B$, ${{ X_name }}$, chân ${{ foot_name }}$ của nó và ảnh ${{ X_name }}'$ (xanh mòng két).{% if dim == 2 %} Màu đỏ là lỗi hay gặp: ảnh qua đường thẳng song song đi qua gốc toạ độ (nét đứt màu xám).{% else %} Đây là mặt phẳng chứa đường thẳng và ${{ X_name }}$.{% endif %}{% if close_X %} ${{ X_name }}$ rất gần đường thẳng, nên phần bên phải phóng to nó.{% endif %}](figure:point_mirrored)

Đừng quên dời theo $A$ trước. Nếu bạn lấy đối xứng ${{ X_name }}$ chỉ qua hướng $e$, bạn được ảnh qua đường thẳng song song đi qua gốc toạ độ: một điểm khác.

## Thị giác máy tính dùng phép tách ở đâu

- **Phần dư.** Độ dài của phần còn lại là khoảng cách từ một điểm tới một đường thẳng: phép thử điểm trong của RANSAC, và là sai số mà phép khớp đường thẳng theo bình phương tối thiểu toàn phần (total least squares) cộng bình phương lại rồi làm cho nhỏ nhất. Với một mặt phẳng, khoảng cách là cái bóng trên pháp tuyến đơn vị, $\lvert n \cdot (Q - A) \rvert$.
- **Tô bóng.** Độ dài của cái bóng trên pháp tuyến, kèm theo dấu, chính là $n \cdot l$ trong định luật Lambert, ở trang sau checkpoint 1.
- **Điểm sáng loá.** Một bề mặt bóng phản xạ ánh sáng theo hướng đối xứng qua pháp tuyến của nó. Lấy $d = n$ có độ dài 1 và $v = l$: công thức của bạn cho $m$ trở thành $2\,(n \cdot l)\,n - l$, hướng phản xạ của mô hình Phong. Điểm sáng loá sáng nhất khi mắt nhìn ngược lại theo hướng đó.

![Một điểm sáng loá, với số liệu riêng: ánh sáng tới từ hướng $l$, và bề mặt có pháp tuyến đơn vị $n$. Bóng của $l$ trên $n$ (tím) ở nguyên chỗ; phần còn lại bị lật, và $m = 2\,(n \cdot l)\,n - l$ là hướng ánh sáng đi tiếp.](figure:phong)

Phép tách này cũng gánh phần lớn đại số tuyến tính phía trước. Gram–Schmidt làm cho các vectơ vuông góc với nhau bằng cách lần lượt bỏ đi các cái bóng, hết hướng này tới hướng khác. Bình phương tối thiểu chiếu lên cả một không gian con cùng lúc, và phần còn lại của nó vuông góc với mọi hướng của không gian con đó: lại là $r \cdot d = 0$, một lần cho mỗi cột.
