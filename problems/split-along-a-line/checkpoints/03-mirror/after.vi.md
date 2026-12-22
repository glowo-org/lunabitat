## Giữ một phần, lật phần kia

![$v$ của bạn và ảnh đối xứng $m$ của nó (xanh mòng két). Cái bóng $p$ ở nguyên chỗ; phần còn lại $r$ lật thành $-r$ (nét đứt).{% if dim == 3 %} Đây là mặt phẳng chứa $v$ và $d$.{% endif %}{% if short_mirror %} Ở đây $p$ rất ngắn: $v$ gần như vuông góc với $d$.{% endif %}](figure:mirrored)

Tấm gương giữ nguyên cái bóng $p$, vì $p$ nằm trên đường thẳng. Nó lật phần còn lại $r$ thành $-r$, ở phía bên kia đường thẳng:

$$
m = p - r = 2p - v = {{ mirror | tex }}
$$

## Điểm

{% if mode == "forward" -%}
Trang trước đã tìm ra chân $F = ({{ foot_X | join(', ') }})$ của đường vuông góc hạ từ $Q$. Nó thay cho $p$, và ảnh nằm ở phía bên kia của chân, cách chân đúng bằng $Q$:

$$
Q' = 2F - Q = ({{ image_X | join(', ') }})
$$
{%- else -%}
Trước hết, dời mọi thứ theo $-A$. Khi đó chân $G$ của đường vuông góc hạ từ $R$ thay cho $p$, và ảnh nằm ở phía bên kia của chân, cách chân đúng bằng $R$:

$$
e = B - A = {{ e | tex }}, \qquad \frac{(R - A) \cdot e}{e \cdot e} = {{ k_tex }}
$$

$$
G = A + \frac{(R - A) \cdot e}{e \cdot e}\, e = ({{ foot_X | join(', ') }})
$$

$$
R' = 2G - R = ({{ image_X | join(', ') }})
$$
{%- endif %}

![Đường thẳng qua $A$ và $B$, ${{ X_name }}$, chân ${{ foot_name }}$ của nó và ảnh ${{ X_name }}'$ (xanh mòng két).{% if dim == 2 %} Màu đỏ là lỗi hay gặp, nói ở bên dưới.{% else %} Đây là mặt phẳng chứa đường thẳng và ${{ X_name }}$.{% endif %}{% if close_X %} ${{ X_name }}$ rất gần đường thẳng, nên phần bên phải phóng to nó.{% endif %}](figure:point_mirrored)

Lỗi hay gặp là quên mất $A$. Nếu bạn lấy đối xứng ${{ X_name }}$ chỉ qua hướng $e = B - A$, bạn được ảnh qua đường thẳng song song đi qua gốc toạ độ{% if dim == 2 %} (nét đứt màu xám){% endif %}: một điểm khác.

Điểm sáng loá (highlight) trên một bề mặt bóng cũng là phép đối xứng này. Thay $d$ bằng pháp tuyến đơn vị (unit normal) $n$, và thay $v$ bằng hướng $l$ về phía nguồn sáng: khi đó $m = 2\,(n \cdot l)\,n - l$ là hướng ánh sáng rời đi.

Vậy một phép tách đã cho bạn cả ba thứ: cái bóng là phần dọc theo đường thẳng, độ dài của phần còn lại là khoảng cách, và lật phần còn lại thì được ảnh đối xứng.
