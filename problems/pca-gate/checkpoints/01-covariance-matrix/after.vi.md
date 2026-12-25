## Năm con số cho cả cụm

Hãy trừ trung bình khỏi mọi hàng của $P$. Bảng $X$ còn lại chứa mỗi mẫu (sample) nhìn từ trung bình, và $C$ là tích của bảng này với chính nó, chia cho số mẫu:

$$
\mu = {{ sh.mean }} \qquad X = {{ sh.X | tex }} \qquad C = \frac{1}{ {{ n }} } X^\top X = {% if sh.whole %}\frac{1}{ {{ n }} } {{ sh.S }} = {% endif %}{{ sh.C }}
$$

![Các mẫu của bạn nhìn từ trung bình $\mu$ của chúng: mỗi đoạn thẳng là một hàng của $X$.](figure:centred)

Với bộ theo dõi (tracker), $\mu$ là màu của vật, và $C$ cho biết màu đó thay đổi thế nào từ điểm ảnh này sang điểm ảnh khác:

- **góc trên bên trái**, ${{ sh.va }}$: phương sai (variance) của $a$, tức trung bình của các bình phương trong cột thứ nhất của $X$;
- **góc dưới bên phải**, ${{ sh.vb }}$: phương sai của $b$;
- **hai góc còn lại**, hai lần số ${{ sh.cov }}$: hiệp phương sai (covariance), tức trung bình của các tích hai phần tử trong mỗi hàng.

{% if sh.up -%}
Hiệp phương sai của bạn dương. Tích dương khi mẫu có cả $a$ lẫn $b$ lớn hơn trung bình, hoặc cả hai đều nhỏ hơn, và với các mẫu của bạn, những tích này lấn át các tích còn lại. Trong hình, cụm của bạn chạy lên về phía bên phải.
{%- else -%}
Hiệp phương sai của bạn âm. Tích âm khi mẫu có $a$ lớn hơn trung bình còn $b$ nhỏ hơn, hoặc ngược lại, và với các mẫu của bạn, những tích này lấn át các tích còn lại. Trong hình, cụm của bạn chạy xuống về phía bên phải.
{%- endif %}

Lỗi hay gặp ở đây là bỏ qua bước đầu và nhân luôn bảng $P$ như nó vốn có:

$$
\frac{1}{ {{ n }} } P^\top P = {{ sh.raw }}
$$

Các số này đo mọi mẫu từ điểm xám ở $(0, 0)$, nên chúng trộn lẫn hai điều: cụm nằm ở đâu, và nó trải ra thế nào. Với chúng, bộ theo dõi không phân biệt được một cụm trải rộng với một cụm nằm xa điểm xám. Trung bình đã cho biết cụm nằm ở đâu rồi, nên $C$ không được nói lại điều đó.

Nếu checkpoint này khó hơn mức đáng lẽ, bài luyện tập dành cho nó là *The Shape of a Cloud*.

## Tiếp theo

Vẫn cụm đó, và hướng mà dọc theo đó màu của nó thay đổi nhiều nhất.
