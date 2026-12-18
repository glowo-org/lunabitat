## Mặt phẳng của bạn

Các mẫu của bạn cho

$$
A = {{ plane.A | tex }} \qquad b = {{ dis | tex }}
$$

và hệ phương trình chuẩn (normal equations)

$$
{{ plane.N | tex }} \begin{bmatrix} u \\ v \\ h \end{bmatrix} = {{ plane.r | tex }}
$$

Nghiệm của nó là $(u, v, h) = ({{ plane.u }},\ {{ plane.v }},\ {{ plane.h }})$, nên mặt đường là mặt phẳng

$$
d = {{ plane.formula }}
$$

Tại $Q$, nó có độ lệch ${{ plane.at_q_work }} = {{ plane.at_q }}$.

![Mặt phẳng khớp được, như camera nhìn thấy. Mỗi đường xám nối những điểm ảnh mà mặt phẳng cho cùng một độ lệch, ghi ở đầu đường. Cạnh mỗi mẫu (đen) là phần dư của nó, giá trị đo được trừ giá trị khớp. Vòng tròn xám đánh dấu trọng tâm của các mẫu. Tại $Q$ (xanh lá), con số là độ lệch của mặt phẳng.](figure:plane_fit)

Từng mẫu một:

{% for r in plane.rows -%}
- tại $({{ r.x }}, {{ r.y }})$, mặt phẳng có ${{ r.fit }}$ và bộ so khớp đo được ${{ r.d }}$: phần dư là ${{ r.left }}${{ ";" if not loop.last else "." }}
{% endfor %}
Không mẫu nào nằm trên mặt phẳng, và các phần dư (leftover) cộng lại bằng 0: ${{ plane.left_sum }} = 0$. Cũng như với đường thẳng, phần dư trực giao với mọi cột của $A$. Nhân mỗi phần dư với $x_i$ của nó, hoặc với $y_i$ của nó, và tổng lại bằng 0.

<!-- page -->

## Mẹo đã làm gì

Phương trình chuẩn thứ ba của bạn là ${{ plane.third }}$. Chia nó cho {{ count }}:

$$
{{ plane.centroid_eq }}
$$

Các số trong đó là các giá trị trung bình. Trọng tâm của các điểm ảnh của bạn là $(\bar{x}, \bar{y}) = ({{ plane.cx }}, {{ plane.cy }})$, và trung bình các độ lệch của bạn là $\bar{d} = {{ plane.cd }}$. Vậy phương trình nói rằng **mặt phẳng tốt nhất đi qua trọng tâm (centroid) của các mẫu**, như đường thẳng tốt nhất đã làm.

Khi bạn dùng phương trình này để khử $h$, bạn dời gốc toạ độ về trọng tâm: mọi điểm ảnh được đo từ $(\bar{x}, \bar{y})$, và mọi độ lệch được đo từ $\bar{d}$. Việc này gọi là **trung tâm hoá (centring)** dữ liệu.

{% for r in plane.rows -%}
- điểm ảnh $({{ r.x }}, {{ r.y }})$ thành $({{ r.dx }}, {{ r.dy }})$, và độ lệch ${{ r.d }}$ của nó thành ${{ r.dd }}${{ ";" if not loop.last else "." }}
{% endfor %}
Trong mỗi cột trong ba cột đã trung tâm hoá, các phần tử cộng lại bằng 0, nên cả ba cột đều trực giao với cột số 1. Điều đó loại $h$ ra khỏi hệ. Còn lại hai phương trình, và các số của chúng là tích vô hướng của các cột đã trung tâm hoá:

$$
\begin{aligned} {{ plane.centred | join(' \\\\ ') }} \end{aligned}
$$

{% if skew -%}
Hai phương trình có chung số hạng với ${{ plane.sxy }}$: cột $x$ đã trung tâm hoá và cột $y$ đã trung tâm hoá của bạn không trực giao với nhau, nên $u$ và $v$ phải được tìm cùng lúc. Dễ bị cám dỗ lấy riêng phương trình thứ nhất để tìm $u$, ${{ plane.u_alone_work }}$. Đó không phải $u = {{ plane.u }}$ của bạn, vì phương trình đó còn chứa cả $v$.
{%- else -%}
Các điểm ảnh của bạn nằm sao cho thêm một số hạng nữa biến mất: cột $x$ đã trung tâm hoá trực giao với cột $y$ đã trung tâm hoá. Khi đó mỗi phương trình chỉ chứa một ẩn, và mỗi hệ số là một phép khớp một ẩn, như ở checkpoint 1: $u = {{ plane.u_work }}$ và $v = {{ plane.v_work }}$. Đừng trông chờ vào điều này. Với phần lớn các bộ điểm ảnh, hai phương trình có chung một số hạng, và $u$ và $v$ phải được tìm cùng lúc.
{%- endif %}

Cuối cùng, phương trình trọng tâm cho $h$:

$$
h = \bar{d} - u\,\bar{x} - v\,\bar{y} = {{ plane.h_work }} = {{ plane.h }}
$$

Hãy để ý sự khác nhau giữa $\bar{d}$ và $h$. Trung bình ${{ plane.cd }}$ là độ lệch của mặt phẳng tại trọng tâm. Còn $h$ là độ lệch của nó tại điểm ảnh $(0, 0)$, một góc của ảnh.{% if plane.h_negative %} $h$ của bạn âm, và đó không phải là lỗi: tại $(0, 0)$, bạn đọc mặt phẳng được kéo dài ra ngoài mặt đường. Ở đó không nhìn thấy mặt đường. Những điểm ảnh mà mặt phẳng có độ lệch 0 tạo thành đường chân trời (horizon), và $(0, 0)$ nằm phía trên nó.{% endif %}

Code cũng trung tâm hoá dữ liệu, vì một lý do khác. Toạ độ điểm ảnh lên tới hàng trăm và bình phương của chúng lên tới hàng chục nghìn, đứng cạnh một cột số 1. Sau khi trung tâm hoá, và co giãn, các số của $A^\top A$ có độ lớn gần nhau, và nghiệm mất ít độ chính xác hơn. Bài *Homography from Point Matches* chuẩn hoá các điểm của nó cũng vì lý do này.

## Sao không dùng ba mẫu?

Ba mẫu của bạn đã xác định được một mặt phẳng. Mặt phẳng qua ba mẫu đầu tiên của bạn là $d = {{ plane.three_formula }}$. Nó khớp chính xác ba mẫu đó. {{ plane.rest }} Tại $Q$, nó cho ${{ plane.three_at_q }}$, chứ không phải ${{ plane.at_q }}$. Chọn ba mẫu khác và bạn lại được một mặt phẳng khác nữa. Mặt phẳng bình phương tối thiểu dùng mọi mẫu, và nó không phụ thuộc vào thứ tự của chúng.

Đó là lý do có nhiều mẫu hơn số ẩn là tin tốt. Mỗi mẫu mang một chút nhiễu, và trong một phép khớp qua tất cả các mẫu, nhiễu triệt tiêu nhau một phần.

## Ba dòng cần nhớ

- Mỗi phép đo một hàng, mỗi ẩn một cột: $A\,w \approx b$.
- Phần dư $b - A\,w$ ngắn nhất khi nó trực giao với mọi cột của $A$. Điều đó cho hệ phương trình chuẩn, $A^\top A\,w = A^\top b$.
- Với một cột $a$, đáp án là một phép chiếu, $w = \frac{a \cdot b}{a \cdot a}$. Với riêng cột số 1, đó là trung bình.

Trong numpy, `np.linalg.lstsq(A, b, rcond=None)[0]` trả về chính $w$ này.

## Nên luyện gì tiếp

- *What a Fit Can Reach*, bài tiếp theo của khối này: các giá trị khớp $A\,w$ như một phép chiếu của $b$, và ma trận thực hiện phép chiếu đó.
- *Lucas–Kanade Flow*: cùng hệ phương trình chuẩn này trong code, với gradient ảnh trong $A$, một lần cho mỗi cửa sổ của ảnh.
- *Robust Line Fitting*: phải làm gì khi một số điểm sai rõ ràng.
