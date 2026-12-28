## Một tốc độ học cho hai độ dốc

Hai độ dốc (slope) là

$$
\frac{\partial L}{\partial w_1} = {{ show.slopes[0] }} \qquad \frac{\partial L}{\partial w_2} = {{ show.slopes[1] }}
$$

Với $\eta = {{ show.valley_rate }}$, một bước biến

$$
w_1 \ \text{thành}\ \ {{ show.turns[0] }} \qquad\quad w_2 \ \text{thành}\ \ {{ show.turns[1] }}
$$

Vậy mỗi bước đưa ${{ show.flat }}$ lại gần 0 thêm một chút. Còn ${{ show.steep }}$ thì đổi dấu: lượt huấn luyện nhảy sang bên kia thung lũng. Đây là ba bước đó{{ show.walk_rounded }}:

$$
{{ show.walk }}
$$

![Ba bước đó từ S và bước thứ tư, với tốc độ học của bạn (trái) và với một tốc độ học lớn hơn (phải).](figure:two_rates)

Hãy nhìn bản đồ bên trái. Theo chiều ngang của thung lũng, mất mát (loss) dốc, nên lượt huấn luyện nhảy từ bên này sang bên kia. Dọc theo thung lũng, mất mát thoải hơn nhiều, nên nó tiến chậm. Gộp lại, ta được một đường zigzag. Đó không phải đường thẳng tới điểm thấp nhất, nhưng nó vẫn đi xuống: mất mát giảm từ {{ show.falls }}.

## Sao không lấy tốc độ học lớn hơn?

Như vậy các bước dọc theo thung lũng sẽ dài hơn. Nhưng cả hai trọng số (weight) dùng chung một tốc độ học (learning rate), nên các cú nhảy ngang thung lũng cũng dài ra. Trên bản đồ bên phải, với $\eta = {{ show.larger }}$, mỗi cú nhảy lại kết thúc xa hơn cú trước. Ở đó mất mát tăng, từ {{ show.climbs }}.

Vậy tốc độ học phải đủ nhỏ cho hướng dốc, và khi đó lượt huấn luyện lại chậm theo hướng thoải. Người ta đã đo xem mất mát của các mạng thật cong đến đâu. Theo một vài hướng, nó cong mạnh, còn theo phần lớn các hướng khác, nó gần như phẳng.

Bài nên luyện tiếp là *Sure and Wrong*: ở đó, bạn tự tìm ra mất mát kéo một trọng số mạnh đến đâu.
