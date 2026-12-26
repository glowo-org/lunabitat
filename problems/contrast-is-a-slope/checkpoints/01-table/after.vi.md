## Một tỉ giá

Từ {{ v[1] }} đến {{ v[3] }}, ảnh gốc tăng {{ show.run }}, và màn hình tăng {{ show.rise }}:

$$
\text{độ dốc} = \frac{\text{thay đổi trên màn hình}}{\text{thay đổi trong ảnh gốc}} = \frac{ {{ T[3] }} - {{ T[1] }} }{ {{ v[3] }} - {{ v[1] }} } = \frac{ {{ show.rise }} }{ {{ show.run }} } = {{ show.slope_tex }}
$$

![Trái: thay đổi trong ảnh gốc (cam) và trên màn hình (tím). Phải: hai đốm của bạn, chênh nhau {{ d }} trong ảnh gốc và {{ show.out }} trên màn hình.](figure:run_and_rise)

Hãy đọc độ dốc (slope) như một tỉ giá. Một thay đổi nhỏ trong ảnh gốc, nhân với độ dốc, là thay đổi trên màn hình:

$$
{{ d }} \cdot {{ show.slope_tex }} = {{ show.out }}
$$

Theo chiều ngược lại thì bạn chia. Để có chênh lệch {{ D }} trên màn hình, ảnh gốc cần chênh lệch

$$
{{ D }} \div {{ show.slope_tex }} = {{ show.din }}
$$

{% if show.pulls -%}
Độ dốc của bạn lớn hơn 1, nên gần {{ v[2] }} đường cong kéo các mức xám gần nhau ra xa nhau. Một độ dốc nhỏ hơn 1 sẽ ép chúng lại gần nhau hơn.
{%- else -%}
Độ dốc của bạn nhỏ hơn 1, nên gần {{ v[2] }} đường cong ép các mức xám gần nhau lại gần nhau hơn. Một độ dốc lớn hơn 1 sẽ kéo chúng ra xa nhau.
{%- endif %}

## Không phải các mức xám, mà là thay đổi của chúng

Lỗi hay gặp là chia chính các mức xám cho nhau: $\frac{ {{ T[2] }} }{ {{ v[2] }} } \approx {{ show.gain }}$. Con số đó so sánh mức xám {{ v[2] }} với mức xám mà nó trở thành. Nó không nói gì về một mức xám bên cạnh. Hãy nghĩ tới một đường cong cộng 30 vào mọi mức xám: cả bức ảnh sáng lên, mà không chênh lệch nào thay đổi. Độ dốc của nó là 1.

## Tiếp theo

Hãy nhìn bốn lần tăng trên màn hình trong bảng của bạn: {{ show.steps }}. Chúng {{ show.trend }}, nên độ dốc không như nhau ở mọi nơi, và độ dốc của bạn là trung bình trên {{ show.run }} mức xám. Tại đúng một mức xám thì nó là bao nhiêu? Muốn biết, bạn phải nhìn gần hơn mức mà một bảng cho phép.
