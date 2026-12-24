## Một nghiệm cộng không gian null

Bạn đã thấy: $q_0$ là nghiệm của $Sq = b$ thì $q_0 + n$ cũng vậy. Ngoài ra không còn nghiệm nào khác: nếu $q_1$ là một nghiệm bất kỳ thì $S\,(q_1 - q_0) = b - b = 0$, nên $q_1$ bằng $q_0$ cộng một vectơ của không gian null. Điều này đúng với mọi ma trận $A$. Chỉ cần $Ax = b$ có nghiệm thì

$$
\text{mọi nghiệm của } Ax = b \;=\; \text{một nghiệm} \;+\; \text{không gian null của } A
$$

Các mẫu của bạn cho thấy cả ba trường hợp.

**Không có nghiệm.** Ở khung hình {{ show.other }}, các phép biến đổi hàng để lại $0 = {{ show.gap }}$ ở hàng cuối. Điều đó sai với mọi $u$, $v$ và $h$.

**Cả một đường thẳng nghiệm.** Ở khung hình {{ show.flat }}, hàng cuối là $0 = 0$. Với $h = 0$, hai hàng phía trên cho một nghiệm, $q_0$. Với $h = 1$ và vế phải bằng 0, chúng cho cơ sở $n$ của không gian null:

$$
q_0 = {{ show.particular | tex }} \qquad n = {{ show.null | tex }} \qquad q = q_0 + t\,n \ \text{ với mọi số } t
$$

$Sn = 0$ nói rằng $n$, nếu đọc như một mặt phẳng, có độ lệch 0 tại cả ba điểm ảnh. Vì vậy cộng thêm $t\,n$ thì ba mẫu vẫn giữ nguyên, còn mặt phẳng xoay quanh chúng như một cánh cửa trên bản lề.

**Một nghiệm.** Tại điểm ảnh thứ tư, $q_0$ có độ lệch ${{ show.particular_at_q }}$ và $n$ có độ lệch ${{ show.null_at_q }}$. Mẫu đo được là ${{ dq }}$, nên

$$
{{ show.particular_at_q }} + t \cdot {{ show.null_at_q_factor }} = {{ dq }} \quad\Longrightarrow\quad t = {{ show.step }}, \qquad q = q_0 + {{ show.step_n }} = {{ show.best | tex }}
$$

![Coi ảnh là mặt sàn, và độ lệch là chiều cao. Có nhiều mặt phẳng đi qua đỉnh của ba cột xanh dương, tức các mẫu của khung hình {{ show.flat }}: hình vẽ hai mặt phẳng như vậy bằng màu tím. Cột tại $Q$ (cam) chọn ra mặt phẳng xanh lá.](figure:planes_on_a_hinge)

$Q$ không nằm trên đường thẳng của ba điểm ảnh kia, nên phương trình của nó nói thêm một điều mới: giờ hạng bằng 3, và không còn biến tự do nào.

## Có bao nhiêu nghiệm?

Rút gọn hệ, kể cả vế phải.

- **Có một hàng $0 = r$, với $r$ khác 0**: không có nghiệm.
- **Không có hàng nào như vậy**: số chiều của không gian null, tức số ẩn trừ hạng, là phần tự do còn lại. Nếu nó bằng 0 thì có đúng một nghiệm; bằng 1 thì có cả một đường thẳng nghiệm; bằng 2 thì có cả một mặt phẳng nghiệm.

Lỗi hay gặp là dừng ở nghiệm đầu tiên tìm được. $q_0$ khớp hoàn toàn với ba mẫu của khung hình {{ show.flat }}, nhưng độ nghiêng của nó là thứ mà ba mẫu chưa hề đo được.

Bài *Homography from Point Matches* dựa vào chính cách đếm này. Bốn cặp điểm khớp cho tám phương trình với chín phần tử của $H$, vế phải bằng 0: hạng 8, và một không gian null có số chiều 1, chính là $H$ với tỉ lệ tuỳ ý. Nếu ba trong bốn điểm nằm trên một đường thẳng ở cả hai ảnh thì hạng giảm xuống: bốn cặp điểm không còn xác định đúng một phép biến đổi xạ ảnh (homography) nữa.
