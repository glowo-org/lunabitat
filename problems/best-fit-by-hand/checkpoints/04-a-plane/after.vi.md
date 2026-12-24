## Mặt phẳng của bạn

$$
{{ plane.N | tex }} \begin{bmatrix} u \\ v \\ h \end{bmatrix} = {{ plane.r | tex }} \quad\Longrightarrow\quad d = {{ plane.formula }}
$$

Tại $Q$, nó có độ lệch (disparity) ${{ plane.at_q_work }} = {{ plane.at_q }}$.

![Mặt phẳng khớp được, như camera nhìn thấy. Dọc theo mỗi đường xám, mặt phẳng có cùng một độ lệch, ghi ở đầu đường. Cạnh mỗi mẫu (đen) là phần dư của nó. Vòng tròn xám đánh dấu trọng tâm của các mẫu. Tại $Q$ (xanh lá), con số là độ lệch của mặt phẳng.](figure:plane_fit)

## Đo từ trọng tâm thì $h$ biến mất

Phần ghi chú bảo bạn bắt đầu từ phương trình chuẩn thứ ba, ${{ plane.third }}$. Chia nó cho {{ count }}:

$$
{{ plane.centroid_eq }}
$$

Các số trong đó đều là trung bình: trọng tâm (centroid) của các điểm ảnh của bạn là $(\bar{x}, \bar{y}) = ({{ plane.cx }}, {{ plane.cy }})$, và trung bình các độ lệch là $\bar{d} = {{ plane.cd }}$. Vậy mặt phẳng tốt nhất đi qua trọng tâm của các mẫu, giống như đường thẳng tốt nhất.

{% set s = plane.rows[0] -%}
Dùng phương trình này để khử $h$ cũng chính là đo mọi thứ từ trọng tâm. Điểm ảnh đầu tiên của bạn $({{ s.x }}, {{ s.y }})$ trở thành $({{ s.dx }}, {{ s.dy }})$, và độ lệch ${{ s.d }}$ của nó trở thành ${{ s.dd }}$. Việc này gọi là **trung tâm hoá (centring)** dữ liệu.

Các số đo từ trung bình của chúng thì cộng lại bằng 0. Vì vậy mọi cột đã trung tâm hoá đều trực giao (orthogonal) với cột số 1, và hệ tách ra: $h$ không còn trong các phương trình của $u$ và $v$. Các số trong hai phương trình này là tích vô hướng của các cột đã trung tâm hoá:

$$
\begin{aligned} {{ plane.centred | join(' \\\\ ') }} \end{aligned}
$$

{% if skew -%}
Mỗi phương trình vẫn chứa cả hai ẩn, nên phải tìm $u$ và $v$ cùng lúc.
{%- else -%}
Các điểm ảnh của bạn nằm ở những vị trí khiến mỗi phương trình chỉ chứa một ẩn. Với phần lớn các bộ điểm ảnh, mỗi phương trình chứa cả hai.
{%- endif %} Với một đường thẳng, trung tâm hoá chỉ để lại một phương trình, của riêng hệ số góc (slope).

Sau đó phương trình trọng tâm cho $h$:

$$
h = \bar{d} - u\,\bar{x} - v\,\bar{y} = {{ plane.h_work }} = {{ plane.h }}
$$

Chỗ dễ sai là lấy trung bình $\bar{d}$ làm $h$. Trung bình là độ lệch của mặt phẳng tại trọng tâm, còn $h$ là độ lệch của nó tại điểm ảnh $(0, 0)$.

Vậy mọi phép khớp trong bài này đều là cùng một việc: mỗi phép đo một hàng, mỗi ẩn một cột, và phần dư (leftover) trực giao với mọi cột. Bài tiếp theo, *What a Fit Can Reach*, xét phần kia, tức các giá trị khớp $A\,w$: chúng là một hình chiếu của $b$.
