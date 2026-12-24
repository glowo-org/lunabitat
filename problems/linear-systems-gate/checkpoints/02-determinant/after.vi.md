## Một con số cho mọi diện tích

Phép dời (shift), tức cột cuối của $G$, chuyển một hình đi chỗ khác mà không làm đổi diện tích của nó. Hai cột đầu, tức ma trận $A$, nhân mọi diện tích có dấu với cùng một số, là **định thức** (determinant):

$$
\det A = {{ show.det_work }} = {{ show.det }}
$$

![Trái: hộp của bạn. Phải: hình bình hành mà phép biến dạng tạo ra từ nó, với các đỉnh theo cùng thứ tự. Màu xanh lam là diện tích có dấu dương, màu đỏ là âm.](figure:box_and_image)

Hộp của bạn rộng ${{ show.w }}$ và cao ${{ show.h }}$, và các đỉnh của nó quay {{ "cùng chiều với" if show.positive else "ngược chiều với" }} $(0, 0)$, $(1, 0)$, $(0, 1)$. Vì vậy diện tích có dấu của nó là ${{ show.box_area }}$, còn của hình bình hành là

$$
{{ show.det }} \cdot {{ "(" ~ show.box_area ~ ")" if show.box_area < 0 else show.box_area }} = {{ show.area }}
$$

{% if show.det < 0 -%}
Định thức âm: phép biến dạng này **có lật** hình. Các đỉnh quay theo một chiều trong ảnh nguồn thì quay theo chiều ngược lại trong ảnh đầu ra.
{%- else -%}
Định thức dương: phép biến dạng này **không lật** hình. Dấu trừ trong đáp số của bạn chỉ do thứ tự của danh sách mà ra.
{%- endif %}

Phép co giãn cũng có định thức, là ${{ show.zoom_sq }} = {{ show.zoom2 }}$. Định thức của hai bước liên tiếp là tích hai định thức của chúng:

$$
{{ show.zoom2 }} \cdot {{ "(" ~ show.det ~ ")" if show.det < 0 else show.det }} = {{ show.factor }}
$$

Lỗi hay gặp ở đây là chỉ tính hệ số co giãn một lần, và trả lời ${{ show.once }}$. Phép co giãn làm đổi cả chiều rộng lẫn chiều cao của mọi hình, nên hệ số ${{ zoom_tex }}$ được tính hai lần.

Nếu checkpoint này khó hơn mức đáng lẽ, bài luyện tập dành cho nó là *Undoing a Warp*.

## Tiếp theo

Vẫn phép biến dạng đó, nhưng đi theo chiều ngược lại.
