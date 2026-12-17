## Một con số cho cả mặt phẳng

$$
\det A = {{ warp.show.det_work }} = {{ warp.show.det }}
$$

![Ô vuông đơn vị (nét đứt) và hình bình hành mà $A$ của bạn tạo ra từ nó, với diện tích có dấu ${{ warp.show.det }}$. {% if warp.show.det < 0 %}Nó màu đỏ: chiều quay từ $a_1$ sang $a_2$ là theo chiều kim đồng hồ.{% else %}Nó màu xanh dương: chiều quay từ $a_1$ sang $a_2$ là ngược chiều kim đồng hồ.{% endif %}](figure:your_parallelogram)

Phép biến dạng của bạn làm mọi diện tích to gấp ${{ warp.show.det | abs }}$ lần{% if warp.show.det < 0 %}, và nó lật mặt phẳng{% else %}, và nó không lật mặt phẳng{% endif %}.

Giờ đến tam giác $P$, $Q$, $R$ của bạn. Các cạnh của nó là $Q - P = ({{ warp.show.u | join(", ") }})$ và $R - P = ({{ warp.show.w | join(", ") }})$. Tích có hướng của chúng là ${{ warp.show.twice_work }} = {{ warp.show.twice }}$, nên diện tích có dấu của tam giác là ${{ warp.show.tri }}$: các đỉnh của nó đi {{ words.sense }}. Ảnh của nó có diện tích có dấu

$$
{{ warp.show.area_work }} = {{ warp.show.area }}
$$

![Tam giác của bạn và ảnh của nó. Mỗi hình màu xanh dương khi các đỉnh đi ngược chiều kim đồng hồ, và màu đỏ khi chúng đi theo chiều kim đồng hồ.](figure:triangle_before_after)

Đó chỉ là một phép nhân. Bạn có thể kiểm tra bằng cách dài. Ba điểm ảnh là

$$
AP = ({{ warp.show.images[0] | join(", ") }}) \qquad AQ = ({{ warp.show.images[1] | join(", ") }}) \qquad AR = ({{ warp.show.images[2] | join(", ") }})
$$

với các cạnh $({{ warp.show.iu | join(", ") }})$ và $({{ warp.show.iw | join(", ") }})$. Tích có hướng của chúng là ${{ warp.show.itwice_work }} = {{ warp.show.itwice }}$, và một nửa của nó lại là ${{ warp.show.area }}$. Cách dài cần các đỉnh để đưa qua ma trận. Cách ngắn thì không, nên nó dùng được cả cho hình không có đỉnh nào.

## Các dấu nói gì

{% if warp.show.det < 0 and warp.show.twice > 0 -%}
Tam giác của bạn đi ngược chiều kim đồng hồ, còn ảnh của nó đi theo chiều kim đồng hồ. Dấu trừ của đáp án đến từ định thức: phép biến dạng này lật bức ảnh, dù nó còn làm gì khác đi nữa.
{%- elif warp.show.det > 0 -%}
Định thức của bạn dương, nên phép biến dạng giữ nguyên chiều đi của mọi đường viền. Tam giác của bạn đi theo chiều kim đồng hồ, đúng như diện tích âm của nó cho thấy, và ảnh của nó vẫn đi theo chiều kim đồng hồ. Dấu trừ của đáp án là của chính tam giác.
{%- else -%}
Tam giác của bạn đi theo chiều kim đồng hồ, đúng như diện tích âm của nó cho thấy. Định thức cũng âm: phép biến dạng lật mặt phẳng, nên ảnh đi ngược chiều kim đồng hồ. Hai dấu trừ thành dấu cộng.
{%- endif %}

Thước kẻ không bao giờ đo ra diện tích âm, nên bạn dễ muốn bỏ dấu của định thức đi. Đừng: độ lớn và dấu trả lời hai câu hỏi khác nhau. Độ lớn cho biết bức ảnh to lên bao nhiêu. Dấu cho biết nó có bị lật hay không, và không thước kẻ nào cho bạn biết điều đó.

Thứ tự của hai tích cũng quan trọng. $bc - ad$, ở đây là ${{ warp.show.swapped }}$, là tích có hướng với cột thứ hai đứng trước. Nó sẽ gọi mọi ánh xạ có lật hình là không lật, và ngược lại.

## Thử xem

![$A$ của bạn thành một ánh xạ cầm nắm được. Kéo đầu mút của $a_1$ và $a_2$ và nhìn con số hiển thị. Kéo $a_2$ băng qua đường thẳng chứa $a_1$: hình bình hành dẹt lại ở $\det = 0$, và ở phía bên kia chữ F bị lật và ô vuông chuyển sang màu đỏ.](figure:drag_your_warp)

<!-- page -->

## Tích của các phần tử trụ

*Three Matches, One Affine Map* kết thúc phép khử của nó bằng một nhận xét: tích của các phần tử trụ (pivot) là một con số mà một bài sau sẽ giải thích. Đây là lời giải thích, trước hết trên ma trận của bạn.

Khử $A$ như bài đó đã làm. Hệ số nhân là $\ell_{21} = {{ warp.show.l21_work }} = {{ warp.show.l21 }}$. Hàng 2 trừ $\ell_{21}$ lần hàng 1 còn lại

$$
U = {{ warp.show.U | tex }}
$$

![Trái: $A$ của bạn, với phần tử trụ đầu tiên (xanh dương) và phần tử mà phép khử xoá đi (cam). Phải: $U$, với hai phần tử trụ (xanh dương).](figure:pivots)

Các phần tử trụ là ${{ warp.A[0][0] }}$ và ${{ warp.show.u22 }}$. Tích của chúng là ${{ warp.show.pivot_product }} = {{ warp.show.det }}$: định thức của $A$.

Đây không phải chuyện may mắn. Hãy nhìn hình bình hành dựng trên hai **hàng** của $A$. Diện tích có dấu của nó là $(a, b) \times (c, d) = ad - bc$, cùng con số như với các cột. Phép khử trừ $\ell_{21}$ lần hàng 1 khỏi hàng 2, và việc đó trượt đầu mút của hàng 2 dọc theo hướng của hàng 1.

![Hình bình hành dựng trên các hàng $r_1$ và $r_2$ của $A$ (nét đứt), và hình dựng trên $r_1$ và $r_2' = r_2 - \ell_{21} r_1$ (tô màu). Đầu mút của hàng 2 trượt dọc theo hướng của $r_1$ (tím, nét đứt): đáy và chiều cao giữ nguyên.](figure:rows_shear)

Sự trượt đó là một phép trượt (shear). Đáy giữ nguyên, chiều cao giữ nguyên, nên diện tích giữ nguyên: phép khử không đổi chỗ hàng không bao giờ làm thay đổi định thức. Cuối cùng, hàng 2 là $(0, u_{22})$, và hình bình hành dựng trên $(u_{11}, u_{12})$ và $(0, u_{22})$ có diện tích $u_{11}\,u_{22}$. Viết bằng chữ: phần tử trụ thứ hai là $d - \tfrac{c}{a}\,b$, và $a$ nhân với nó là $ad - bc$.

$$
\det A = \text{tích của các phần tử trụ}
$$

Phần tử trụ cuối bằng 0 nghĩa là định thức bằng 0: ma trận ép dẹt mọi diện tích. Trong *Three Matches, One Affine Map*, phần tử trụ cuối bằng 0 khi ba điểm thẳng hàng. Ma trận đó có ba hàng, và một checkpoint sau sẽ quay lại với nó.

## Tiếp theo

Cho đến giờ chỉ có một ánh xạ. Một chuỗi xử lý (pipeline) nối nhiều ánh xạ lại với nhau. Nhân hết các ma trận của chúng là cách chậm để biết chuỗi đó làm gì với diện tích.
