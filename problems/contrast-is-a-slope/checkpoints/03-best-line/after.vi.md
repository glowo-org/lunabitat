## Một điểm và một độ dốc xác định một đường thẳng

Độ dốc (slope) tại $x_1 = {{ x1 }}$ là $m = {{ show.m1 }}$, và đường cong biến ${{ x1 }}$ thành ${{ show.f1 }}$. Đường thẳng cũng phải làm như vậy, nên chỉ còn một lựa chọn cho $b$:

$$
{{ show.m1 }} \cdot {{ x1 }} + b = {{ show.f1 }} \quad\Longrightarrow\quad b = {{ show.b }}
$$

![Đường cong của bạn và tiếp tuyến (tangent) của nó tại $x_1 = {{ x1 }}$ (xanh lá). Tại $x = 0$, đường thẳng ở độ cao $b$.](figure:best_line)

Với các mức xám gần ${{ x1 }}$, hai thanh trượt đặt ở $m = {{ show.m1 }}$ và $b = {{ show.b }}$ làm gần đúng những gì đường cong của bạn làm. Ở xa thì không.

Hãy xem mỗi thanh trượt làm gì với hai mức xám gần nhau. $b$ được cộng vào cả hai, nên không làm thay đổi chênh lệch của chúng. $m$ thì nhân vào chênh lệch đó, đúng như một độ dốc. Vậy thứ mà thanh trượt gọi là độ tương phản (contrast) chính là một độ dốc.

## Độ cao tại 0

Lỗi hay gặp là lấy độ cao của đường cong tại ${{ x1 }}$, tức là ${{ show.f1 }}$, làm $b$. Nhưng $b$ là độ cao của đường thẳng tại $x = 0$. Từ đó đến ${{ x1 }}$, đường thẳng còn đi lên thêm ${{ show.m1 }} \cdot {{ x1 }} = {{ show.climb }}$, và bạn phải bớt phần đó đi.

## Tiếp theo

Mỗi mức xám của đường cong có độ tương phản riêng. Ở đâu thì nó đúng bằng độ tương phản bạn muốn?
