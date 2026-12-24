{%- if pose.mode == 'w2c' -%}
{%- set M, v, o, src, dst = 'R', 't', 'C', 'máy ảnh', 'thế giới' -%}
{%- else -%}
{%- set M, v, o, src, dst = 'Q', 'C', 't', 'thế giới', 'máy ảnh' -%}
{%- endif -%}
## {{ 'Trở ra khỏi' if pose.mode == 'w2c' else 'Trở vào' }} máy ảnh

{% if pose.mode == 'w2c' %}Máy ảnh có toạ độ máy ảnh là $(0, 0, 0)$, nên $R\,C + t = 0$.{% else %}Gốc toạ độ thế giới có toạ độ thế giới là $(0, 0, 0)$ và toạ độ máy ảnh là $t$, nên $Q\,t + C = 0$.{% endif %} Để lấy ${{ o }}$ ra, hãy hoàn tác ${{ M }}$. Đây là một phép quay, nên ma trận chuyển vị (transpose) của nó làm được việc đó, không phải giải gì cả:

$$
{{ o }} = -{{ M }}^\top {{ v }} = -\frac{1}{ {{ pose.den }} } {{ k2.Nt | tex }} {{ pose.v | tex }} = {{ k2.origin | tex }}
$$

Hướng thì chỉ bị quay, nên phép tịnh tiến không tham gia vào:

$$
{{ M }}^\top d = \frac{1}{ {{ pose.den }} } {{ k2.Nt | tex }} {{ pose.d | tex }} = {{ k2.ray | tex }}
$$

![Cùng cảnh đó trong toạ độ {{ dst }}, với hai đáp án của bạn: mũi tên nét đứt ${{ o }}$ và mũi tên xanh lục. Lần này các mũi tên màu là các trục của {{ src }}.](figure:other_side)

## Vì sao $-{{ v }}$ là chưa đủ

$-{{ v }} = ({{ k2.minus_v | join(", ") }})$ là đúng mũi tên cần tìm, đi từ {{ "gốc toạ độ thế giới tới máy ảnh" if pose.mode == 'w2c' else "máy ảnh tới gốc toạ độ thế giới" }}. Nhưng các số của nó được đếm dọc theo các trục của {{ src }}, còn ${{ o }}$ được đếm dọc theo các trục của {{ dst }}. Ma trận chuyển vị chính là thứ đổi hệ trục. Nếu quên chuyển vị, $-{{ M }}\,{{ v }}$ quay sai chiều: ${{ M }}$ nhận toạ độ {{ dst }}, mà ${{ v }}$ lại ở trong toạ độ {{ src }}.

## Đảo chiều cả tư thế

Cũng hai bước đó đưa mọi điểm trở lại: bỏ phép tịnh tiến đi, rồi hoàn tác phép quay.

{% if pose.mode == 'w2c' -%}
$$
X_{\text{world}} = R^\top (X_{\text{cam}} - t) = R^\top X_{\text{cam}} + C
$$
{%- else -%}
$$
X_{\text{cam}} = Q^\top (X_{\text{world}} - C) = Q^\top X_{\text{world}} + t
$$
{%- endif %}

Vậy nghịch đảo của một tư thế lại là một tư thế. Cả hai dạng đều được dùng: COLMAP và OpenCV lưu dạng dẫn vào máy ảnh, các bộ dữ liệu NeRF và Blender lưu dạng dẫn ra khỏi máy ảnh. Code dùng nhầm dạng này thành dạng kia vẫn chạy, chỉ là mọi máy ảnh đều nằm sai chỗ. Vì thế, gặp tư thế nào cũng hãy hỏi xem nó dẫn theo chiều nào.

## Tiếp theo

Một máy ảnh và thế giới là hai hệ toạ độ. Checkpoint tiếp theo có ba: hai máy ảnh, và thân robot mang chúng.
