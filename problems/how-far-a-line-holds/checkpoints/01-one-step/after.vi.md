## Đường thẳng giữ nguyên độ dốc lúc xuất phát

Căn bậc hai là một luỹ thừa có một biểu thức ở bên trong, nên muốn có độ dốc (slope) của đường cong, bạn cần quy tắc chuỗi (chain rule):

$$
x'(t) = {{ show.front }}{% if show.front in ("", "-") %}{% else %} \cdot {% endif %}\frac{1}{2\sqrt{t^2 + {{ s }}^2}} \cdot 2t = {{ show.front }}\frac{t}{\sqrt{t^2 + {{ s }}^2}}
$$

Tại $t = {{ t0 }}$, căn bằng {{ show.r0 }}. Vậy ở đó điểm ảnh có giá trị xám ${{ m }} {{ show.signed_r0 }} = {{ show.x0 }}$, và độ dốc là ${{ show.dot }}\frac{ {{- t0 -}} }{ {{- show.r0 -}} } = {{ show.slope }}$. Từ {{ t0 }} đến {{ t1 }}, mức nhiễu (noise level) thay đổi một lượng $-{{ show.step }}$. Bước này đi tới

$$
{{ show.x0 }} + {{ show.slope_par }} \cdot (-{{ show.step }}) = {{ show.line }}
$$

Trên đường cong, căn bằng {{ show.r1 }} tại $t = {{ t1 }}$, và giá trị xám là ${{ m }} {{ show.signed_r1 }} = {{ show.x1 }}$. Vậy phần lệch (miss) là

$$
{{ show.x1 }} - {{ show.line }} = {{ show.miss }}
$$

![Trái: bước của bạn. Phải: đoạn cuối của nó, phóng to. Xanh lá: phần lệch.](figure:one_step)

{% if show.darker -%}
Điểm đến quá tối. Khi nhiễu giảm, đường cong phẳng dần: điểm ảnh tối đi ngày càng chậm. Nhưng bộ lấy mẫu (sampler) vẫn đi với độ dốc mà nó có lúc xuất phát, nên nó đi quá xa.
{%- else -%}
Điểm đến quá sáng. Khi nhiễu giảm, đường cong phẳng dần: điểm ảnh sáng lên ngày càng chậm. Nhưng bộ lấy mẫu (sampler) vẫn đi với độ dốc mà nó có lúc xuất phát, nên nó đi quá xa.
{%- endif %}

Đường cong này không phải là bịa ra. Giả sử giá trị xám của các ảnh sạch phân bố quanh {{ m }} theo hình quả chuông (phân bố Gauss), với độ lệch chuẩn (standard deviation) là {{ s }}. Khi đó, đường mà một điểm ảnh phải đi theo đúng là một đường cong như của bạn.

## Mức nhiễu giảm

Lỗi hay gặp là lấy bước bằng $+{{ show.step }}$, và đi tới ${{ show.up }}$. {% if show.darker %}Độ dốc dương, nên giá trị xám tăng khi $t$ tăng. Nhưng ở đây $t$ giảm, và giá trị xám giảm theo.{% else %}Độ dốc âm, nên giá trị xám giảm khi $t$ tăng. Nhưng ở đây $t$ giảm, và giá trị xám tăng lên.{% endif %}

## Tiếp theo

Đường thẳng bị lệch vì độ dốc thay đổi trên đường đi. Nó thay đổi nhanh đến đâu, và bước của bạn có tận dụng được điều đó không?
