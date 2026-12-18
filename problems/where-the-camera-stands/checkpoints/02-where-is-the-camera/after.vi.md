{%- if pose.mode == 'w2c' -%}
{%- set M, v, o, src, dst, sub = 'R', 't', 'C', 'máy ảnh', 'thế giới', 'c' -%}
{%- else -%}
{%- set M, v, o, src, dst, sub = 'Q', 'C', 't', 'thế giới', 'máy ảnh', 'w' -%}
{%- endif -%}
## {{ 'Ra khỏi' if pose.mode == 'w2c' else 'Trở vào' }} máy ảnh

{% if pose.mode == 'w2c' %}Máy ảnh là điểm có toạ độ máy ảnh $(0, 0, 0)$:

$$
R\,C + t = 0 \qquad \text{so} \qquad R\,C = -t
$$
{% else %}Gốc toạ độ thế giới có toạ độ thế giới $(0, 0, 0)$. Gọi toạ độ máy ảnh của nó là $t$, và đưa cả hai vào tư thế:

$$
Q\,t + C = 0 \qquad \text{so} \qquad Q\,t = -C
$$
{% endif %}
Bây giờ hãy hoàn tác ${{ M }}$. Nó là một phép quay, nên nghịch đảo của nó là ma trận chuyển vị của nó, và không có gì phải giải:

$$
{{ o }} = -{{ M }}^\top {{ v }}
$$

Với các số của bạn,

$$
{{ M }}^\top = \frac{1}{ {{ pose.den }} } {{ k2.Nt | tex }}
$$

Mỗi phần tử của ${{ M }}^\top {{ v }}$ là tích vô hướng của một **cột** của ${{ M }}$ với ${{ v }}$. Hãy để $\tfrac{1}{ {{ pose.den }} }$ lại đến cuối:

$$
\begin{aligned} {{ k2.v_work[0] }} \\ {{ k2.v_work[1] }} \\ {{ k2.v_work[2] }} \end{aligned}
$$

Chia cho ${{ pose.den }}$ và đổi dấu:

$$
{{ o }} = -\frac{1}{ {{ pose.den }} } {{ k2.Ntv | tex }} = {{ k2.origin | tex }}
$$

Hãy kiểm tra độ dài. Với ${{ v }}$: ${{ k2.v_len }}$. Với ${{ o }}$: ${{ k2.origin_len }}$. Chúng bằng nhau, như phải thế: cả hai vectơ nối cùng hai điểm, máy ảnh và gốc toạ độ thế giới, từ hai đầu ngược nhau và trong hai hệ toạ độ.

## Hai đáp án trông có vẻ đúng

**Phép tịnh tiến với các dấu bị đổi**, $-{{ v }} = ({{ k2.minus_v | join(", ") }})$. Nó có độ dài đúng. Nhưng ba số của ${{ v }}$ được đếm dọc theo các trục của {{ src }}, còn đáp án phải được đếm dọc theo các trục của {{ dst }}. Đổi dấu không đổi được các trục. Đó là vòng tròn đỏ trên bản vẽ mặt bằng.

**Ma trận không chuyển vị:**

$$
-{{ M }}\,{{ v }} = {{ k2.straight | tex }}
$$

Ở đây ${{ M }}$ được dùng nguyên như vậy, và nó dẫn sai chiều: ${{ M }}$ nhận toạ độ {{ dst }} và cho ra toạ độ {{ src }}, mà ${{ v }}$ thì đã ở trong toạ độ {{ src }} rồi. {% if k2.straight_whole %}Với các số của bạn, nó thậm chí còn ra số nguyên và cũng có độ dài đúng, nên không có gì báo cho bạn biết.{% else %}Các phân số là một lời cảnh báo: tư thế của bạn được tạo ra sao cho đáp án đúng là số nguyên.{% endif %}

## Hướng

Một hướng chỉ bị quay, nên phép tịnh tiến không tham gia vào:

$$
d_{\text{ {{- 'world' if pose.mode == 'w2c' else 'cam' -}} }} = {{ M }}^\top d
$$

Vẫn ba cột đó, lấy tích vô hướng với $d$:

$$
\begin{aligned} {{ k2.d_work[0] }} \\ {{ k2.d_work[1] }} \\ {{ k2.d_work[2] }} \end{aligned}
$$

$$
{{ M }}^\top d = \frac{1}{ {{ pose.den }} } {{ k2.Ntd | tex }} = {{ k2.ray | tex }}
$$

Độ dài lại được giữ nguyên: ${{ k2.d_len }}$, và ${{ k2.ray_len }}$.

Trừ ${{ v }}$ khỏi $d$ trước sẽ là coi hướng như một điểm. {% if pose.mode == 'w2c' %}Điểm ảnh đúng là nhìn thấy một điểm của cảnh, nhưng bạn không được cho biết điểm đó xa bao nhiêu. Bạn chỉ biết đường tới nó, và một đường đi thì không có vị trí.{% else %}Drone đi qua các điểm khi nó bay, nhưng $d$ không nói đó là những điểm nào. Nó chỉ nói drone di chuyển theo đường nào, và một đường đi thì không có vị trí.{% endif %}

<!-- page -->

## Cùng cảnh đó, nhìn từ phía bên kia

![Cảnh của bạn trong toạ độ {{ dst }}. {% if pose.mode == 'w2c' %}Hình vuông xám là một mảnh mặt đất ở gốc toạ độ thế giới. Mũi tên nét đứt $C$ dẫn tới máy ảnh. Các mũi tên màu là các trục của máy ảnh, và mũi tên xanh lục là hướng của điểm ảnh.{% else %}Máy ảnh ở gốc và nhìn dọc theo $z_c$. Mũi tên nét đứt $t$ dẫn tới gốc toạ độ thế giới, có một mảnh mặt đất. Các mũi tên màu là các trục của thế giới, và mũi tên xanh lục là hướng mà drone bay.{% endif %}](figure:other_side)

Hãy so sánh hình này với hình trong đề bài. Đó là cùng một cảnh. Trong đề bài, các trục của {{ dst }} là các mũi tên màu, và chúng là các **cột** của ${{ M }}$. Bây giờ các trục của {{ src }} là các mũi tên màu, và chúng là các **hàng** của ${{ M }}$:

$$
x_{{ sub }} = {{ k2.rows[0] | tex }} \qquad y_{{ sub }} = {{ k2.rows[1] | tex }} \qquad z_{{ sub }} = {{ k2.rows[2] | tex }}
$$

Vậy một ma trận chứa cả hai hệ toạ độ. Đọc theo cột, ${{ M }}$ cho thấy các trục của {{ dst }} như {{ src }} nhìn thấy chúng. Đọc theo hàng, nó cho thấy các trục của {{ src }} như {{ dst }} nhìn thấy chúng. Điều này đúng vì các hàng của một ma trận trực giao cũng trực chuẩn, như checkpoint 1 đã tìm ra.

{% if pose.mode == 'w2c' %}Bạn rất hay cần một hàng của $R$: máy ảnh nhìn dọc theo trục $z$ của nó, nên **hàng thứ ba của $R$** là hướng máy ảnh nhìn, trong toạ độ thế giới: chính là $z_c$ ở trên.{% else %}Bạn rất hay cần một cột của $Q$: máy ảnh nhìn dọc theo trục $z$ của nó, nên **cột thứ ba của $Q$** là hướng máy ảnh nhìn, trong toạ độ thế giới. Trong tư thế dẫn vào máy ảnh, $R = Q^\top$, cũng ba số đó là hàng thứ ba.{% endif %}

## Nghịch đảo của một tư thế là một tư thế

Hãy ghép hai kết quả lại với nhau. {% if pose.mode == 'w2c' %}Từ $X_{\text{cam}} = R\,X_{\text{world}} + t$ bạn được

$$
X_{\text{world}} = R^\top (X_{\text{cam}} - t) = R^\top X_{\text{cam}} + C \qquad C = -R^\top t
$$
{% else %}Từ $X_{\text{world}} = Q\,X_{\text{cam}} + C$ bạn được

$$
X_{\text{cam}} = Q^\top (X_{\text{world}} - C) = Q^\top X_{\text{world}} + t \qquad t = -Q^\top C
$$
{% endif %}
Nó có cùng dạng như trước: một phép quay và một phép tịnh tiến. Phép quay mới là ma trận chuyển vị, còn phép tịnh tiến mới là phép tịnh tiến cũ, được quay ngược lại và đổi dấu. Làm như vậy thêm một lần nữa và bạn quay về chỗ ban đầu.

Cả hai dạng đều được dùng. COLMAP và OpenCV lưu tư thế dẫn vào máy ảnh. Các bộ dữ liệu NeRF, Blender và phần lớn robot lưu tư thế dẫn ra khỏi máy ảnh, trong đó phép tịnh tiến là vị trí của máy ảnh. Các bộ dữ liệu NeRF và Blender cũng thường dùng các trục máy ảnh khác: $y$ hướng lên, và máy ảnh nhìn dọc theo $-z$. Một chương trình đọc dữ liệu nhầm dạng này thành dạng kia vẫn chạy, vì cả hai đều là một phép quay cùng ba số nữa. Nhưng khi đó mọi máy ảnh đều đứng sai chỗ: {% if pose.mode == 'w2c' %}ở $t$, trong khi lẽ ra phải ở $-R^\top t${% else %}ở $-Q^\top C$, trong khi lẽ ra phải ở $C${% endif %}. Vì thế, trước khi dùng một tư thế lấy từ một tệp, hãy hỏi xem nó dẫn theo chiều nào.

## Tiếp theo

Một máy ảnh và thế giới là hai hệ toạ độ. Checkpoint tiếp theo có ba: hai máy ảnh, và thân robot mang chúng.
