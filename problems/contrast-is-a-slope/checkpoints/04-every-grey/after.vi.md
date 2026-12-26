## Để cả mức xám ở dạng chữ

Muốn tìm một mức xám từ độ dốc (slope) của nó, bạn cần độ dốc tại mọi mức xám. Vậy hãy để $x$ ở dạng chữ, như $h$. Nhân phá ngoặc, đường cong của bạn là

$$
f(x) = {{ show.poly }}
$$

Đi thêm một bước (step), $x^2$ trở thành $(x + h)^2 = x^2 + 2xh + h^2$. Vậy thay đổi trên màn hình là

$$
f(x + h) - f(x) = {{ show.change }}
$$

Chia cho $h$, rồi cho bước nhỏ dần:

$$
\frac{f(x + h) - f(x)}{h} = {{ show.whole }} {{ show.minus_a }}h \qquad \text{nên} \qquad f'(x) = {{ show.whole }}
$$

Bản thân đạo hàm (derivative) cũng là một hàm số: đưa vào một mức xám, nhận về độ dốc ở đó. Cho nó bằng ${{ k }}$:

$$
{{ show.whole }} = {{ k }} \quad\Longrightarrow\quad x = {{ show.xk_tex }}
$$

![Trên: độ dốc của đường cong của bạn tại mọi mức xám, và mức xám mà ở đó nó bằng ${{ k }}$ (xanh lá). Dưới: cùng một chênh lệch nhỏ tại năm mức xám, trong ảnh gốc và trên màn hình.](figure:slope_everywhere)

{% if mode == "lighter" -%}
Đường cong của bạn kéo các mức xám tối ra xa nhau và ép các mức xám sáng lại gần nhau, giống đường cong ở phần mở đầu, vốn làm hiện rõ các tấm ván và làm mất mây.
{%- else -%}
Đường cong của bạn làm ngược lại đường cong ở phần mở đầu: nó ép các mức xám tối lại gần nhau và kéo các mức xám sáng ra xa nhau. Nó sẽ làm mây rõ hơn và làm các tấm ván khó thấy hơn.
{%- endif %} Chỉ tại mức xám chính giữa, nơi độ dốc là 1, các chênh lệch nhỏ mới giữ nguyên.

## Độ dốc không phải là mức xám

Lỗi hay gặp là giải $f(x) = {{ k }}$. Phương trình đó hỏi mức xám nào trở thành ${{ k }}$ trên màn hình{% if k > 1 %}, mà không mức xám nào sáng hơn màu trắng, tức là 1{% endif %}. Còn độ dốc cho biết điều gì xảy ra với một chênh lệch.

## Tiếp theo

Vậy đạo hàm là một tỉ giá. Một thay đổi nhỏ của đầu vào, nhân với độ dốc, là thay đổi của đầu ra. Việc huấn luyện một mạng dùng nó cho từng trọng số (weight): đạo hàm cho biết sai số thay đổi bao nhiêu khi trọng số đó thay đổi một chút.

Ở đây bạn đã tìm mọi độ dốc bằng một bước nhỏ dần. Với một công thức dài hơn, cách đó rất tốn công, và có những quy tắc làm việc đó thay bạn. *What One Pixel Costs* là bài nên luyện tiếp: nó tách một công thức dài thành những phần có độ dốc dễ tìm.
