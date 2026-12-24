## Nhân các bước với nhau

Nhìn xem một bước làm gì với ô vuông đơn vị là bạn biết định thức của nó:

{% for s in chain.steps -%}
{% if s.kind == "turn" -%}
- **Phép quay $R$: $1$.** Nó di chuyển tờ giấy mà không kéo giãn hay lật tờ giấy, dù góc quay là bao nhiêu.
{% elif s.kind == "zoom" -%}
- **Phép phóng $Z$: ${{ s.det }}$.** Cả hai cạnh của ô vuông đều được nhân với ${{ s.factor_tex }}$, nên diện tích của nó thành ${{ s.factor_tex }} \cdot {{ s.factor_tex }} = {{ s.det }}$. Chỉ tính hệ số một lần là lỗi dễ mắc nhất trên trang này.
{% elif s.kind == "mirror" -%}
- **Phép đối xứng $F$: $-1$.** Nó không làm đổi diện tích nào, và nó lật tờ giấy.
{% elif s.kind == "shear" -%}
- **Phép trượt $S$: $1$.** Ô vuông thành một hình bình hành có cùng đáy và cùng chiều cao. Hệ số ${{ s.factor_tex }}$ cho biết mọi thứ trượt đi bao xa, chứ không phải to lên bao nhiêu.
{% else -%}
- **Ánh xạ $B$: ${{ s.det }}$.** Ở đây bạn tính từ các phần tử: ${{ s.det_work }} = {{ s.det }}$.
{% endif -%}
{% endfor %}

![Ô vuông đơn vị và chữ F sau mỗi bước, tính cả các bước trước đó, mỗi khung một tỉ lệ riêng. Ô vuông màu xanh dương khi định thức tính đến đó dương, và màu đỏ khi nó âm. Chữ F nhỏ ở góc cho biết bức ảnh có đang bị lật hay không.](figure:pipeline_running)

Với cả chuỗi, hãy nhân chúng lại:

$$
\det M = {{ chain.show.det_names }} = {{ chain.show.det_values }} = {{ chain.show.det }}
$$

Hình tròn có diện tích $\pi \cdot {{ chain.r }}^2 = {{ chain.show.disc_before }}\,\pi$, nên hình elip có diện tích

$$
\lvert \det M \rvert \cdot {{ chain.show.disc_before }}\,\pi = {{ chain.show.disc_tex }}
$$

Bạn không hề phải tìm xem hình elip nằm theo hướng nào hay dài bao nhiêu. {% if chain.show.negative %}Dấu trừ của $\det M$ không hiện ra ở đường viền của nó, mà chỉ ở phần ảnh bên trong, đã bị lật.{% else %}$\det M$ của bạn dương: phép đối xứng lật bức ảnh một lần, ánh xạ $B$ lật một lần nữa, nên cuối cùng bức ảnh không bị lật.{% endif %}

{% if chain.show.shrinks -%}
Con số này còn là một lời cảnh báo. Chuỗi của bạn thu nhỏ ảnh, nên một điểm ảnh của ảnh ra ứng với ${{ chain.show.per_output }}$ điểm ảnh của ảnh nguồn, và một phép biến dạng chỉ đọc ảnh nguồn tại một điểm sẽ bỏ sót một phần. Đó là lý do *Gaussian Pyramid* làm mờ ảnh trước khi thu nhỏ.
{%- else -%}
Con số này còn có thể là một lời cảnh báo. Khi $\lvert \det M \rvert$ nhỏ hơn 1, điều không xảy ra với chuỗi của bạn, một điểm ảnh của ảnh ra ứng với nhiều điểm ảnh của ảnh nguồn, và một phép biến dạng chỉ đọc ảnh nguồn tại một điểm sẽ bỏ sót một phần trong số đó. Đó là lý do *Gaussian Pyramid* làm mờ ảnh trước khi thu nhỏ.
{%- endif %}

## Tiếp theo

Định thức cho biết ánh xạ nhân diện tích lên bao nhiêu lần. Vòng lặp tô ảnh ra còn cần cả đường quay về.
