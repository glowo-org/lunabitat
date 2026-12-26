## Số hạng của parabol tăng theo bình phương của bước

Ở cuối tầm (reach), số hạng của parabol có độ lớn đúng bằng giới hạn. Hãy giải ra bước:

$$
\frac{1}{2}\,|x''(t)|\,h^2 = {{ show.limit }} \quad\Longrightarrow\quad h = \sqrt{\frac{ {{- show.two_limits -}} }{|x''(t)|}}
$$

Theo checkpoint 2, độ lớn của $x''(t)$ là ${{ show.size }}\frac{ {{- s -}} ^2}{r^3}$, trong đó căn $r$ bằng {{ show.r0 }} tại $t = {{ t0 }}$ và bằng {{ show.r1 }} tại $t = {{ t1 }}$. Vậy

$$
\begin{array}{r|r|r} t & |x''(t)| & \text{tầm} \\ \hline {{ t0 }} & {{ show.bend0_size }} & {{ show.early }} \\ {{ t1 }} & {{ show.bend1_size }} & {{ show.late }} \end{array}
$$

Các số trong bảng đã được làm tròn. Ở cuối tầm tính từ $t = {{ t0 }}$, đường thẳng thật ra lệch khoảng {{ show.really }}, không phải ${{ show.limit }}$, vì các số hạng đứng sau parabol còn cộng thêm vào. Vậy số hạng của parabol không cho bạn phần lệch (miss) chính xác, nhưng nó cho biết phần lệch lớn cỡ nào.

Bước {{ show.step }} của bạn từ $t = {{ t0 }}$ dài gấp khoảng {{ show.ratio }} lần tầm. Số hạng của parabol thì gấp bình phương của số đó, tức là {{ show.over }} lần giới hạn.

Lỗi hay gặp là quên bình phương, và làm cho bước ngắn đi {{ show.over }} lần, đúng bằng số lần mà số hạng này vượt giới hạn. Như vậy bước còn {{ show.short }}, và ở đó số hạng này chỉ khoảng {{ show.short_part }}. Một bước như thế ngắn hơn mức cần thiết.

## Nhiễu càng ít, đường cong càng uốn mạnh

Mức nhiễu (noise level) càng thấp thì $r$ càng nhỏ, và độ lớn của $x''(t)$ càng lớn. Vì vậy tầm ngắn dần khi nhiễu giảm:

![Cả chặng đường của điểm ảnh của bạn, với mỗi bước dài đúng bằng tầm tại nơi nó bắt đầu. Bước cuối bị cắt ở 0.](figure:shrinking_steps)

Nhiều bộ lấy mẫu (sampler) thật cũng làm như vậy: chúng đi những bước dài khi nhiễu còn mạnh, và những bước ngắn ở đoạn cuối.

## Tiếp theo

Ở đây bạn muốn phần lệch thật nhỏ. Trong checkpoint cuối, chính phần lệch là con số bạn cần, với mười chữ số đúng.
