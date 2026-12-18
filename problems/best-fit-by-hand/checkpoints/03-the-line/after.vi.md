## Đường thẳng của bạn

$$
y = {{ line.formula }}
$$

![Bốn điểm của bạn và đường thẳng bình phương tối thiểu của chúng (xanh lá). Mỗi đoạn tím là một phần dư, thẳng dọc theo cột của nó, kèm giá trị. Điểm rỗng là trọng tâm của bốn điểm.](figure:fitted_line)

Từng cột một:

{% for r in line.rows -%}
- ở cột ${{ r.x }}$, đường thẳng ở ${{ r.fit }}$ và điểm ở ${{ r.y }}$: phần dư là ${{ r.left }}${{ ";" if not loop.last else "." }}
{% endfor %}
Tổng bình phương của chúng là ${{ line.sse_work }} = {{ line.sse }}$.

Hãy nhìn hình thêm một lần: không một điểm nào trong bốn điểm nằm trên đường thẳng. Đường thẳng tốt nhất cho tất cả các điểm lại không đi qua điểm nào.

## Hai phương trình nói gì

Cộng bốn phần dư (leftover) của bạn lại:

$$
{{ line.left_sum }} = 0
$$

Giờ hãy nhân mỗi phần dư với $x_i$ của nó trước:

$$
{{ line.left_x }} = 0
$$

Cả hai số 0 đều không phải tình cờ. Đó là hai phương trình chuẩn của bạn, đọc theo nghĩa "phần dư trực giao với mỗi cột của $A$".

- **Trực giao với cột số 1:** các phần dư cộng lại bằng 0. Các điểm nằm trên đường thẳng nhiều bao nhiêu thì nằm dưới nhiều bấy nhiêu. Phương trình này còn nói thêm một điều. Chia $m \sum x_i + 4q = \sum y_i$ cho 4, và nó nói rằng đường thẳng đi qua **trọng tâm (centroid)** của các điểm, tức điểm có toạ độ là trung bình các $x_i$ và trung bình các $y_i$. Trọng tâm của bạn là $({{ line.centroid | join(', ') }})$.
- **Trực giao với cột $x$:** các phần dư không nghiêng về một phía. Nếu chúng âm ở bên trái và dương ở bên phải, một đường thẳng có hệ số góc lớn hơn sẽ khớp tốt hơn.

<!-- page -->

## Những đường thẳng trông có vẻ đúng

- **Qua hai trong số các điểm.** Đường thẳng qua điểm đầu tiên và điểm cuối cùng của bạn là $y = {{ line.two_formula }}$. Nó khớp chính xác hai điểm đó và dồn toàn bộ sai số cho hai điểm còn lại. Tổng bình phương của nó là ${{ line.two_sse }}$, so với ${{ line.sse }}$ của bạn.
- **Trung bình của các hệ số góc.** Từ mỗi điểm tới điểm kế tiếp, các hệ số góc (slope) là {{ line.slopes }}. Trung bình của chúng là ${{ line.slope_mean }}$, và đó không phải $m = {{ line.m }}$ của bạn. {% if line.even %}Các cột của bạn cách đều nhau, nên trong trung bình này hai điểm ở giữa triệt tiêu nhau: nó là hệ số góc từ điểm đầu tới điểm cuối, và các điểm ở giữa không có tiếng nói nào.{% else %}Trung bình này cho một bước ngắn giữa hai cột cùng một lá phiếu như một bước dài. Nhưng nhiễu làm hệ số góc của một bước ngắn thay đổi nhiều hơn hẳn.{% endif %}
- **Khoảng cách vuông góc.** Nếu bạn đo mỗi khoảng cách vuông góc với đường thẳng, thì bình phương của nó sẽ bằng bình phương phần dư của bạn chia cho $1 + m^2 = {{ line.one_plus }}$, và tổng của chúng sẽ là ${{ line.square_distances }}$. Làm cho *những* khoảng cách đó nhỏ là một bài toán khác, gọi là **bình phương tối thiểu toàn phần (total least squares)**. Nó đối xử với $x$ và $y$ như nhau. Nó cần vectơ riêng (eigenvector) từ một khối bài sau, và bài *Robust Line Fitting* dùng nó.

## Một điểm xấu

Bình phương tối thiểu bình phương các phần dư. Vì vậy một điểm lệch xa có sức nặng lớn hơn hẳn các điểm khác: xa gấp mười lần thì nặng gấp trăm lần. Một điểm cạnh sai, nằm trên một bóng râm hay một vết nứt trên đường, kéo cả đường thẳng về phía nó. Bài *Robust Line Fitting* bắt đầu từ điểm yếu này: trước hết nó quyết định tin những điểm nào, rồi mới khớp.

## Tiếp theo

Một đường thẳng có hai ẩn, nhưng phương pháp không quan tâm có bao nhiêu ẩn. Thêm một ẩn là thêm một cột vào $A$. Checkpoint cuối cùng khớp một mặt phẳng.
