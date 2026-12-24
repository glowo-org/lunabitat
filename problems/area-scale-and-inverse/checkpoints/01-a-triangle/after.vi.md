## Một con số cho mọi hình

$$
\det A = {{ warp.show.det_work }} = {{ warp.show.det }}
$$

Phép biến dạng của bạn làm mọi diện tích to gấp ${{ warp.show.det | abs }}$ lần{% if warp.show.det < 0 %}, và có lật mặt phẳng{% else %}, và không lật mặt phẳng{% endif %}. Tam giác của bạn có diện tích có dấu là ${{ warp.show.tri }}$, nên sau phép biến dạng nó có diện tích có dấu là

$$
{{ warp.show.area_work }} = {{ warp.show.area }}
$$

![Tam giác của bạn, trước và sau phép biến dạng. Hình có màu xanh dương khi các đỉnh đi ngược chiều kim đồng hồ, và màu đỏ khi chúng đi theo chiều kim đồng hồ.](figure:triangle_before_after)

Bạn không phải đưa đỉnh nào qua ma trận cả, nên cách này dùng được cho cả những hình không có đỉnh.

Vì sao ở đâu cũng là con số đó? Hãy nhìn lưới xiên dưới đây. Ma trận giữ cho các đường kẻ thẳng, song song và cách đều nhau, nên mọi ô vuông nhỏ đều trở thành cùng một hình bình hành. Mà hình nào cũng ghép từ những ô vuông nhỏ.

![$A$ của bạn: hãy kéo đầu mút của $a_1$ và $a_2$. Kéo $a_2$ băng qua đường thẳng chứa $a_1$: hình bình hành dẹt lại khi $\det = 0$, và sang phía bên kia thì chữ F đổi thành hình trong gương của nó.](figure:drag_your_warp)

## Đừng bỏ dấu

{% if warp.show.det < 0 and warp.show.twice > 0 -%}
Tam giác của bạn đi ngược chiều kim đồng hồ, còn sau phép biến dạng nó đi theo chiều kim đồng hồ. Dấu trừ của đáp số đến từ định thức: phép biến dạng này lật bức ảnh.
{%- elif warp.show.det > 0 -%}
Định thức của bạn dương, nên đường viền nào cũng giữ nguyên chiều đi. Dấu trừ của đáp số là của chính tam giác: nó đi theo chiều kim đồng hồ, và sau phép biến dạng vẫn vậy.
{%- else -%}
Tam giác của bạn đi theo chiều kim đồng hồ. Định thức cũng âm: phép biến dạng lật bức ảnh, nên sau đó tam giác đi ngược chiều kim đồng hồ. Hai dấu trừ thành dấu cộng.
{%- endif %}

Không cây thước nào đo ra diện tích âm, nên người ta dễ bỏ dấu đi. Nhưng chỉ có dấu mới cho bạn biết hình có bị lật hay không. Code tìm một phép quay khớp với các cặp điểm khớp luôn kiểm tra dấu này: một "phép quay" có định thức $-1$ thật ra là một phép lật, và không chuyển động thật nào của một vật cứng tạo ra được nó.

## Tiếp theo

Cho đến giờ mới có một ánh xạ. Một chuỗi xử lý (pipeline) nối nhiều ánh xạ lại với nhau, và nhân hết các ma trận của chúng là cách chậm để biết nó làm gì với diện tích.
