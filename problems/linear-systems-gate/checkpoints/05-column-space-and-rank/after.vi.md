{% set s = fifth -%}
{% set X = "K" if case == "landings" else "T" -%}
## Đếm bằng phần tử trụ, lấy cột của ${{ X }}$

Cột 2 của ${{ X }}$ bằng ${{ s.ratio }}$ lần cột 1, nên nó không thêm hướng mới nào. Phép khử chỉ tìm được **phần tử trụ** (pivot) ở cột 1 và cột 3, và hàng cuối trở thành toàn số 0:

![Trái: ma trận của bạn. Phải: những gì phép khử để lại, với các phần tử trụ (xanh dương). Những cột có phần tử trụ được tô màu ở bên trái.](figure:pivot_columns)

Có hai phần tử trụ: ${{ X }}$ có **hạng** (rank) 2, và một cơ sở của không gian cột của nó có 2 vectơ, chẳng hạn cột 1 và cột 3 của chính ${{ X }}$:

$$
({{ s.basis[0] | join(", ") }}) \qquad ({{ s.basis[1] | join(", ") }})
$$

{% if case == "landings" -%}
Vế phải cũng đi qua đúng các bước đó và trở thành $\left({{ s.z | join(", ") }}\right)$. Khi ấy hàng cuối trở thành $0 = {{ s.last }}$, nên hệ chỉ có nghiệm khi $k = {{ s.k }}$.

![Ba điểm nguồn của bạn nằm trên một đường thẳng đi qua tâm ảnh (xanh lá). Bên cạnh mỗi điểm là giá trị $x'$ của nó.](figure:along_the_line)

Hình vẽ cũng cho thấy điều đó. Dọc theo một đường thẳng của ảnh nguồn, giá trị $x'$ của một phép biến dạng thay đổi đều. Điểm 3 bằng điểm 1 cộng ${{ s.t }}$ lần bước đi từ điểm 1 tới điểm 2, và các giá trị $x'$ cũng đi theo như vậy:

$$
k = {{ s.work }} = {{ s.k }}
$$

Một cặp điểm khớp thứ ba nằm trên đường thẳng đó không cho biết thêm điều gì: giá trị $x'$ của nó hoặc phù hợp với hai cặp kia, hoặc mâu thuẫn với chúng.
{%- else -%}
Một vectơ của không gian cột bằng $\alpha$ lần vectơ thứ nhất cộng $\beta$ lần vectơ thứ hai, và thành phần cuối của nó là $\beta$. Với một điểm của ảnh ra, thành phần đó bằng 1. Vì vậy ước lượng này chạm tới các điểm $({{ s.h | join(", ") }}) + \alpha\,({{ s.u | join(", ") }})$, và không chạm tới điểm nào khác: đó là một đường thẳng của ảnh ra.

![Mọi điểm mà ước lượng chạm tới đều nằm trên đường màu tím; điểm màu tím là điểm ứng với $\alpha = 0$. Cột $x = {{ third.at }}$ (nét đứt) cắt đường đó tại một điểm (xanh lá).](figure:reached_line)

Trên cột $x = {{ third.at }}$, thành phần thứ nhất quyết định $\alpha$, và khi đó thành phần thứ hai chính là $k$:

$$
{{ s.first }} \;\Longrightarrow\; \alpha = {{ s.alpha }} \qquad k = {{ s.work }} = {{ s.k }}
$$
{%- endif %}

Lỗi hay gặp ở đây là đọc cơ sở từ ma trận mà phép khử để lại. Cột 1 và cột 3 của ma trận đó, $\left({{ s.left[0] | join(", ") }}\right)$ và $\left({{ s.left[1] | join(", ") }}\right)$, đều kết thúc bằng 0, nên mọi tổ hợp của chúng cũng vậy. Nhưng ${{ X }}$ chạm tới được chính cột thứ ba của nó, là cột kết thúc bằng 1. Các phép biến đổi hàng (row operation) giữ nguyên không gian null của một ma trận, nhưng có thể làm thay đổi không gian cột của nó, như ở đây. Phần tử trụ cho biết phải lấy những cột nào, còn bản thân các cột thì lấy từ ${{ X }}$.

Nếu checkpoint này khó hơn mức đáng lẽ, bài luyện tập dành cho nó là *None, One or a Line of Them*; checkpoint 3 của bài đó tìm một giá trị $k$ như vậy.

## Đã xong khối này

Khi bài kiểm tra này được chấp nhận, bạn đã hoàn thành khối *Linear systems, inverses and determinants*.

Khối tiếp theo là *Bases and orthogonality*, bắt đầu với bài *A Grid of Your Own*. Trong bài đó, $A z + t$ của bài kiểm tra này mang một ý nghĩa khác: $z$ là một địa chỉ trên một lưới nghiêng, các cột của $A$ là các bước đi trên lưới, còn $t$ là điểm xuất phát của lưới.
