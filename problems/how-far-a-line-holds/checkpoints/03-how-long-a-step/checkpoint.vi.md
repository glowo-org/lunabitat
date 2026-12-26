---
title: Một bước được dài đến đâu
label_early: "Tầm tại $t = {{ t0 }}$, viết dưới dạng số dương"
label_late: "Tầm tại $t = {{ t1 }}$, viết dưới dạng số dương"
---
Số hạng của parabol, $\frac{1}{2}\,x''(t)\,h^2$, là thứ đầu tiên mà đường thẳng bỏ qua, và khi bước ngắn, nó chiếm phần lớn phần lệch (miss). Vì vậy nó cho bạn biết một bước theo đường thẳng sẽ sai khoảng bao nhiêu, trước khi bạn bước.

Giả sử bạn cho phép giá trị xám sai đến một giới hạn nào đó, ở đây là {% if show.one %}1 đơn vị{% else %}nửa đơn vị, ${{ show.limit }}${% endif %}. Chừng nào số hạng của parabol, dù dương hay âm, có độ lớn không vượt quá giới hạn đó, bạn còn tin đường thẳng. Bước dài nhất mà điều này còn đúng, ở đây ta gọi là **tầm (reach)**:

![Không phải đường cong của bạn: đường thẳng, parabol, và tầm. Ở cuối tầm, hai đường cách nhau đúng bằng giới hạn cho phép.](figure:what_reach_means)

Điểm ảnh của bạn vẫn như trước:

$$
x(t) = {{ show.curve }}
$$

Hãy tìm tầm tại hai mức nhiễu (noise level): nơi bước của bạn bắt đầu, và nơi nó kết thúc.

## Cần nộp

- Tầm tại $t = {{ t0 }}$, cho một bước tới mức nhiễu thấp hơn.
- Tầm tại $t = {{ t1 }}$, cho một bước tới mức nhiễu thấp hơn.

Hãy dùng số hạng của parabol, không phải phần lệch thật, và dùng giới hạn ${{ show.limit }}$. Tầm là độ dài của một bước, nên gõ cả hai dưới dạng số dương. Gõ căn bậc hai như `sqrt(2/3)` cũng được. Số thập phân thì phải đúng đến bốn chữ số thập phân.

<!-- hints -->
Ở cuối tầm: $h^2$ thoả phương trình nào?
<!-- /hints -->
