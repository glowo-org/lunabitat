## Để bước ở dạng chữ

Một phép tính là đủ cho mọi bước (step). Hãy để $h$ ở dạng chữ. Tại mức xám ${{ x0 }} + h$, dấu ngoặc $1 - x$ trở thành

$$
1 - ({{ x0 }} + h) = {{ show.rest }} - h
$$

và công thức cho

$$
f({{ x0 }} + h) = {{ show.at_step }}
$$

Trước hết, chỉ nhân hai dấu ngoặc cuối với nhau:

$$
({{ x0 }} + h)({{ show.rest }} - h) = {{ show.product }}
$$

Rồi thay vào, và gom các số hạng:

$$
f({{ x0 }} + h) = {{ show.f0 }} + {{ show.m }}\,h {{ show.minus_a }}h^2
$$

Số đầu tiên là $f({{ x0 }})$. Bớt nó đi, rồi chia cho bước:

$$
\frac{f({{ x0 }} + h) - f({{ x0 }})}{h} = \frac{ {{ show.m }}\,h {{ show.minus_a }}h^2 }{h} = {{ show.m }} {{ show.minus_a }}h
$$

Với $h = 0.1$ ta được ${{ show.q1 }}$, và với $h = 0.01$ ta được ${{ show.q2 }}$. Bước càng nhỏ, số hạng cuối còn lại càng ít. Vậy độ dốc (slope) tiến dần về

$$
f'({{ x0 }}) = {{ show.m }}
$$

## Nhìn thật gần, đường cong là đường thẳng

![Đường cong của bạn (xanh dương) tại $x_0 = {{ x0 }}$, mỗi hình phóng to gấp mười lần hình trước, và đường thẳng có độ dốc ${{ show.m }}$ đi qua cùng điểm đó (xanh lá). Điểm màu xám cách đó một bước.](figure:zooms)

Ở hình cuối, bạn khó phân biệt được đường cong với đường xanh lá. Vì vậy một con số là đủ: với những mức xám nằm gần nhau, đường cong làm đúng những gì một đường thẳng làm.

## Chia trước

Lỗi hay gặp là đặt $h = 0$ ngay từ đầu. Khi đó không có gì thay đổi trong ảnh gốc, không có gì thay đổi trên màn hình, và $\frac{0}{0}$ không cho biết gì. Cả hai thay đổi đều nhỏ dần về 0, nhưng thương của chúng thì không. Vậy hãy chia trước, rồi mới cho $h$ nhỏ dần.

## Tiếp theo

Gần một mức xám, đường cong của bạn gần như là một đường thẳng. Đó là đường thẳng nào?
