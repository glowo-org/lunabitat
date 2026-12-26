## Từ trong ra ngoài

Gọi biểu thức dưới dấu căn là $q$. Chỉ có $x$ thay đổi, còn {{ y }} giữ nguyên, nên số hạng thứ hai của tổng có độ dốc (slope) 0:

$$
q = x^2 + {{ show.yy }} \qquad \text{có độ dốc } 2x \text{ theo } x
$$

Khoảng cách là một luỹ thừa của $q$:

$$
d = q^{1/2} \qquad \text{có độ dốc } \tfrac{1}{2}\,q^{-1/2} = \frac{1}{2\sqrt{q}} = \frac{1}{2d} \text{ theo } q
$$

Nhân hai độ dốc với nhau:

$$
\text{độ dốc của } d \text{ theo } x = \frac{1}{2d} \cdot 2x = \frac{x}{d}
$$

Đây là **quy tắc chuỗi (chain rule)**. Tại $t = {{ time }}$, vật (object) đã đi được $x = {{ show.x }}$ điểm ảnh, và $d = {{ show.d }}$. Vậy trượt thêm một điểm ảnh thì khoảng cách tăng ${{ show.slope }}$ điểm ảnh. Còn $x$ tăng {{ speed }} mỗi khung hình (frame), thêm một mắt xích nữa của chuỗi:

$$
{{ speed }} \cdot \frac{ {{- show.x -}} }{ {{- show.d -}} } = {{ show.rate }}
$$

Vì sao lại nhân? Độ dốc là một tỉ giá. Một thay đổi nhỏ của $x$, nhân với $2x$, là thay đổi của $q$. Thay đổi đó, nhân với $\frac{1}{2d}$, là thay đổi của $d$.

![Khoảng cách theo quãng trượt, với độ dốc tại $x = {{ show.x }}$ và tại quãng trượt mà bạn phải tìm. Đường nét đứt có độ dốc 1.](figure:distance_curve)

Đường cong bắt đầu nằm ngang. Hộp (box) vốn đã lệch {{ y }} điểm ảnh, nên điểm ảnh đầu tiên sang ngang gần như không làm khoảng cách tăng. Khi đã trượt xa, mỗi điểm ảnh làm nó tăng gần trọn một điểm ảnh. Ở giữa, độ dốc là ${{ show.share }}$ khi $\frac{x}{d} = {{ show.share }}$. Bình phương hai vế, với $d^2 = x^2 + {{ show.yy }}$:

$$
{{ show.q2 }}\,x^2 = {{ show.p2 }}\,(x^2 + {{ show.yy }}) \quad\Longrightarrow\quad {{ show.r2 }}\,x^2 = {{ show.p2 }} \cdot {{ show.yy }}
$$

Bây giờ lấy căn hai vế:

$$
x = {{ show.leg_ratio }} \cdot {{ y }} = {{ show.x1 }}
$$

## Độ dốc ở bên trong

Lỗi hay gặp là dừng lại ở $\frac{1}{2d} {{ show.outer }}$. Số đó cho biết $d$ thay đổi nhanh đến đâu theo $q$. Nhưng vật di chuyển theo $x$, và $q$ thay đổi nhanh gấp ${{ show.inner }}$ lần $x$.

## Tiếp theo

Bây giờ bạn có ba công cụ: luỹ thừa, tích, và một công thức nằm trong một công thức khác. IoU của lần trượt cần cả ba.
