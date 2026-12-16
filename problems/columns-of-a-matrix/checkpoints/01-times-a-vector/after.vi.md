## Các cột là gì

Vectơ $e_{{ k }}$ yêu cầu {% if k == 1 %}một bước dọc theo mũi tên thứ nhất và không bước nào dọc theo mũi tên thứ hai{% else %}không bước nào dọc theo mũi tên thứ nhất và một bước dọc theo mũi tên thứ hai{% endif %}:

$$
A e_{{ k }} = {{ ek[0] }}\,a_1 + {{ ek[1] }}\,a_2 = {{ (a1 if k == 1 else a2) | tex }}
$$

Vậy đáp án chính là cột {{ k }} của $A$, giữ nguyên. Tương tự, $e_{{ other }}$ (một bước {% if other == 1 %}sang phải{% else %}lên trên{% endif %}) cho cột còn lại, ${{ other_column | tex }}$.

Hai vectơ $e_1 = (1, 0)$ và $e_2 = (0, 1)$ đi một bước dọc theo mỗi trục. Chúng được gọi là các **vectơ cơ sở chuẩn (standard basis vectors)** của mặt phẳng. Nhờ chúng, các cột của ma trận có ý nghĩa:

- cột 1 là chỗ $A$ đưa $e_1$ tới;
- cột 2 là chỗ $A$ đưa $e_2$ tới.

"Đưa tới" là cách nói đúng. Nhân với $A$ là một **ánh xạ (map)**: một vectơ đi vào, và một vectơ khác đi ra.

## Chuyện gì xảy ra với mọi vectơ khác

$x$ của bạn cũng là một đường đi. Nó đi dọc theo hai vectơ cơ sở, và các phần tử của nó là hệ số:

$$
x = {{ x_on_basis }}
$$

Giờ nhìn lại những gì bạn đã tính:

$$
A x = {{ x_on_columns }} = {{ Ax | tex }}
$$

Các hệ số vẫn như cũ. Chỉ có các mũi tên thay đổi: $a_1$ thay cho $e_1$, và $a_2$ thay cho $e_2$.

![Trái: đường đi tới $x$ trên các ô vuông đơn vị của $e_1$ và $e_2$. Phải: cũng đường đi đó trên các hình bình hành của $a_1$ và $a_2$ kết thúc tại $Ax$.](figure:same_recipe)

Ma trận chỉ làm đúng việc này. Nó di chuyển hai vectơ cơ sở, và mọi vectơ khác di chuyển theo: cùng một đường đi, trên các mũi tên đã di chuyển. Các ô vuông đơn vị của lưới trở thành hình bình hành, và $Ax$ nằm ở cùng vị trí giữa các hình bình hành như $x$ nằm giữa các ô vuông: {{ x[0] | abs }} {{ "bước" if x[0] > 0 else "bước lùi" }} dọc theo $a_1$, rồi {{ x[1] | abs }} {{ "bước" if x[1] > 0 else "bước lùi" }} dọc theo $a_2$.
{% if thin_a %}
Hai cột của bạn gần như nằm trên một đường thẳng, nên ánh xạ của bạn ép dẹt tờ giấy: các hình bình hành rất mỏng. Một bài sau, *Undoing a Warp*, đo xem một ánh xạ ép dẹt đến mức nào.
{% endif %}
## Thử xem

Dưới đây lại là $A$ của bạn, lần này trên cả mặt phẳng. Mũi tên xanh dương là $a_1$, chỗ $e_1$ rơi vào. Mũi tên cam là $a_2$, chỗ $e_2$ rơi vào. Ma trận dưới hình cho thấy toạ độ của chúng, làm hai cột của nó.

Kéo đầu một mũi tên và xem lưới chạy theo. Chữ F ban đầu nằm trong ô vuông đơn vị. Khi chữ F trông như bị soi gương, tờ giấy đã bị lật mặt.

![$A$ của bạn như một ánh xạ của mặt phẳng. Đặt đầu mũi tên xanh dương ở $(0, 1)$ và đầu mũi tên cam ở $(-1, 0)$: tờ giấy quay một phần tư vòng.](figure:drag_the_map)

## Một lỗi cần để ý

Các phần tử của $x$ nhân với các **cột** của $A$. Nếu bạn đặt chúng lên các hàng (row) thay vào đó (ở đây viết thành hàng),

$$
{{ x_on_rows }} = ({{ rows_combined | join(", ") }})
$$

bạn sẽ được một vectơ khác. Các hàng của ma trận cũng có ý nghĩa, nhưng là một ý nghĩa khác. Checkpoint 3 sẽ giải thích.

## Tiếp theo

Giờ đi theo chiều ngược lại. Bạn không được cho ma trận, chỉ có một ánh xạ của mặt phẳng và những chỗ nó đưa hai điểm tới.
