## Càng ở xa, một điểm càng có tiếng nói

Các cột của $A$ là $x$ và cột toàn số 1, $\mathbf{1}$. Hãy làm cho chúng trực giao: trừ trung bình $\bar{x}$ khỏi mọi $x_i$. Cột **đã trung tâm hoá (centred)** $c$, với $c_i = x_i - \bar{x}$, có tổng bằng 0, nên nó trực giao với $\mathbf{1}$, mà mặt phẳng vẫn như cũ. Giờ bạn được phép chiếu lên từng cột rồi cộng lại. Với $S = c^\top c$ và $n$ điểm:

$$
P = \frac{\mathbf{1}\,\mathbf{1}^\top}{n} + \frac{c\,c^\top}{S} \qquad\text{nên}\qquad P_{ii} = \frac{1}{n} + \frac{c_i^2}{S}
$$

Đòn bẩy (leverage) tăng theo bình phương khoảng cách tới trung bình. Trung bình của bạn là $\bar{x} = {{ k4.mean }}$, nên $c = ({{ k4.c | join(',\\ ') }})$ và $S = {{ k4.S }}$:

$$
\begin{aligned} {% for r in k4.rows %}x_{{ r.no }} = {{ r.x }}: \quad & \tfrac{1}{4} + {{ r.share }} = {{ r.lev }}{{ " \\\\[0.6em] " if not loop.last }}{% endfor %} \end{aligned}
$$

Các đòn bẩy luôn cộng lại bằng số ẩn, ở đây là 2. Riêng điểm {{ k4.far_no }} đã có ${{ k4.lev_far }}$, và ba điểm kia chia nhau phần còn lại.

## Một điểm ở xa che giấu sai sót của chính nó

Khi chỉ có hàng của điểm {{ k4.far_no }} dịch đi, $p = P\,b$ thay đổi một lượng bằng ${{ k4.slip }}$ lần **cột {{ k4.far_no }}** của $P$:

$$
{{ k4.delta_factor }}{{ k4.column | tex }} = {{ k4.move | tex }}
$$

![Điểm {{ k4.far_no }} dịch từ vòng tròn rỗng tới chấm đặc, và đường thẳng khớp xoay từ đường xám sang đường xanh lá. Các con số cho biết nó dịch đi bao nhiêu tại mỗi hoành độ trong bốn hoành độ của bạn.](figure:two_lines)

Chỗ dễ sai là dùng đường chéo ở đây. Đường chéo cho biết mỗi điểm tác động thế nào lên hàng khớp của chính nó; còn một cột cho biết một điểm tác động thế nào lên cả bốn hàng khớp.

Điểm {{ k4.far_no }} dịch đi ${{ k4.slip }}$, và đường thẳng dịch theo nó một lượng ${{ k4.move_far }}$. Vì vậy phần dư (leftover) của nó chỉ thay đổi một lượng ${{ k4.hidden }}$. Nếu tìm điểm xấu theo độ lớn của phần dư, bạn khó mà nhận ra điểm này. Đó là lý do *Robust Line Fitting* không tin vào một phép khớp qua tất cả các điểm: nó khớp một đường thẳng qua vài điểm mỗi lần, rồi đếm xem có bao nhiêu điểm khác đồng tình.

Bạn chưa hề dùng tới các $y_i$ của mình. $P$ chỉ biết bạn đo ở đâu, không biết bạn đo được gì, và chừng đó đã đủ để nói phép khớp sẽ nghe theo phép đo nào.
