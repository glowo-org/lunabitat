## Kết quả cho thấy gì

Phép tịnh tiến (shift) $t$ dời một hình đi mà không làm đổi diện tích của nó, nên chỉ $A$ có tác dụng. $A$ nhân mọi diện tích có dấu với định thức (determinant) của nó:

$$
\det A = {{ show.det_work }} = {{ show.det }}
$$

![Bên trái: hộp của bạn. Bên phải: hình bình hành mà phép biến dạng tạo ra từ nó, các góc theo cùng thứ tự. Màu xanh dương nghĩa là diện tích có dấu dương, màu đỏ là âm.](figure:box_and_image)

Hộp rộng ${{ show.w }}$ và cao ${{ show.h }}$. Theo thứ tự của danh sách, các góc của nó quay {{ "cùng chiều với" if show.positive else "ngược chiều với" }} $(0, 0)$, $(1, 0)$, $(0, 1)$, nên diện tích có dấu của nó là ${{ show.box_area }}$. Hình bình hành có

$$
{{ show.det }} \cdot {{ "(" ~ show.box_area ~ ")" if show.box_area < 0 else show.box_area }} = {{ show.area }}
$$

{% if show.det < 0 -%}
Định thức âm: phép biến dạng này **lật** hình như qua gương. Các góc quay một chiều trong ảnh nguồn sẽ quay chiều ngược lại trong ảnh đầu ra. Vì thế mà dấu đổi từ {{ "dương sang âm" if show.positive else "âm sang dương" }}.
{%- else -%}
Định thức dương: phép biến dạng này **không lật** hình, và các góc của hình bình hành quay theo đúng chiều các góc của hộp. Dấu trừ trong diện tích của bạn chỉ đến từ thứ tự của danh sách. Một phép biến dạng có định thức âm sẽ biến nó thành dấu cộng.
{%- endif %}

![Co giãn theo hệ số ${{ zoom_tex }}$: hình vuông đơn vị (nét đứt) trở thành một hình vuông có cạnh dài ${{ zoom_tex }}$ (màu tím). Hãy đếm các ô nhỏ trong mỗi hình.](figure:zoom_square)

Bây giờ đến phép co giãn. Nó làm cả hai cạnh của mọi hình vuông nhỏ dài gấp ${{ zoom_tex }}$ lần, nên nó nhân mọi diện tích với ${{ show.zoom_sq }} = {{ show.zoom2 }}$, chứ không phải với ${{ zoom_tex }}$. Ma trận của nó là ${{ zoom_tex }}$ lần ma trận đơn vị, có định thức ${{ show.zoom2 }}$. Định thức của hai bước là tích các định thức của chúng:

$$
{{ show.zoom2 }} \cdot {{ "(" ~ show.det ~ ")" if show.det < 0 else show.det }} = {{ show.factor }}
$$

Một phép co giãn với hệ số dương không bao giờ lật hình, nên dấu vẫn là dấu của $\det A$.

Nếu checkpoint này khó hơn mức đáng lẽ, bài luyện tập dành cho nó là *Undoing a Warp*.

## Tiếp theo

Vẫn phép biến dạng đó, chạy theo chiều ngược lại.
