## Các cột là nơi các vectơ cơ sở rơi tới

Vectơ $e_{{ k }}$ bảo bạn đi {% if k == 1 %}một bước dọc theo mũi tên thứ nhất và không bước nào dọc theo mũi tên thứ hai{% else %}không bước nào dọc theo mũi tên thứ nhất và một bước dọc theo mũi tên thứ hai{% endif %}:

$$
A e_{{ k }} = {{ ek[0] }}\,a_1 + {{ ek[1] }}\,a_2 = {{ (a1 if k == 1 else a2) | tex }}
$$

Vậy đáp án chính là cột {{ k }} của $A$, giữ nguyên. Tương tự, $e_{{ other }}$ (một bước {% if other == 1 %}sang phải{% else %}lên trên{% endif %}) cho ra cột còn lại.

Hai vectơ $e_1 = (1, 0)$ và $e_2 = (0, 1)$ được gọi là các **vectơ cơ sở chuẩn (standard basis vectors)** của mặt phẳng, còn phép nhân với $A$ là một **ánh xạ (map)**: một vectơ đi vào, và một vectơ khác đi ra. Vậy mỗi cột của ma trận đều có ý nghĩa:

- cột 1 là nơi $A$ đưa $e_1$ tới;
- cột 2 là nơi $A$ đưa $e_2$ tới.

## Mọi vectơ khác đi theo chúng

Vectơ $x$ của bạn cũng là một đường đi, dọc theo hai vectơ cơ sở. Hãy so nó với thứ bạn đã tính:

$$
x = {{ x_on_basis }} \qquad \qquad A x = {{ x_on_columns }} = {{ Ax | tex }}
$$

Các hệ số vẫn như cũ. Chỉ có các mũi tên thay đổi: $a_1$ thay cho $e_1$, và $a_2$ thay cho $e_2$. Ma trận chỉ làm đúng một việc này: nó di chuyển hai vectơ cơ sở, và mọi vectơ khác vẫn đi đường cũ, trên các mũi tên mới.

![Trái: đường đi tới $x$ trên các ô vuông đơn vị. Phải: cũng đường đi đó, trên các hình bình hành của $a_1$ và $a_2$, kết thúc tại $Ax$.{% if thin_a %} Các hình bình hành rất dẹt, vì hai cột của bạn gần như nằm trên một đường thẳng.{% endif %}](figure:same_recipe)

![Ma trận $A$ của bạn, xem như một ánh xạ của mặt phẳng: đầu mũi tên xanh dương là nơi $e_1$ rơi tới, đầu mũi tên cam là nơi $e_2$ rơi tới, còn lưới và chữ F đi theo chúng. Đặt đầu xanh dương ở $(0, 4)$ và đầu cam ở $(-4, 0)$: tờ giấy xoay một phần tư vòng, và mọi độ dài trên đó tăng gấp 4.](figure:drag_the_map)

Lỗi hay gặp là lấy tổ hợp của các **hàng (row)** của $A$ thay vì các cột. Khi đó bạn được một vectơ khác:

$$
{{ x_on_rows }} = ({{ rows_combined | join(", ") }})
$$

## Tiếp theo

Giờ đi theo chiều ngược lại: bạn được cho một ánh xạ của mặt phẳng, và phải tìm ma trận của nó.
