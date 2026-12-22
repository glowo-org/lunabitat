## Bước tác động trước đứng bên phải

{% set one = two.show.pipe1 %}{% set other = two.show.pipe2 -%}
Hãy theo điểm mốc $K = ({{ two.K | join(", ") }})$ của bạn qua quy trình 1. {{ words.pipe1_first | capitalize }} đến trước và đưa nó tới ${{ one.first_name }}K = ({{ one.step | join(", ") }})$. Rồi {{ words.pipe1_last }} đưa điểm đó tới ${{ one.last_name }}({{ one.first_name }}K) = ({{ one.end | join(", ") }})$. Theo quy tắc $A(Bx) = (AB)x$, đây là $({{ one.last_name }}{{ one.first_name }})K$, và với mọi điểm khác cũng vậy:

$$
M_1 = {{ one.product }} = {{ one.left | tex }} {{ one.right | tex }} = {{ one.M | tex }}
$$

![Quy trình 1, từng bước một (nét đứt: trước bước đó). Ở cuối, mũi tên xanh dương và mũi tên cam là các cột của $M_1$.](figure:pipeline_1)

Quy trình 2 làm {{ words.pipe2_first }} trước, nên ma trận của nó là tích theo thứ tự ngược lại, và $K$ kết thúc tại $({{ other.end | join(", ") }})$:

$$
M_2 = {{ other.product }} = {{ other.left | tex }} {{ other.right | tex }} = {{ other.M | tex }}
$$

![Quy trình 2, trong cùng khung.](figure:pipeline_2)

Vậy một tích gọi tên các bước của nó **từ phải sang trái**: bước đầu ở bên phải, bước cuối ở bên trái. Vectơ đứng bên phải, và ma trận sát nó là ma trận chạm tới nó trước. Lỗi hay gặp là viết các thừa số theo thứ tự bạn nói ra các bước: làm vậy thì được ma trận của quy trình kia.

Hai kết quả khác nhau vì phép kéo giãn luôn kéo dọc theo trục $x$ và trục $y$, mà một bức hình đã bị quay thì nằm khác đi so với hai trục đó.

## Tiếp theo

Cả hai bước đều giữ gốc toạ độ đứng yên, như mọi ma trận hai hàng hai cột. Nhưng gốc toạ độ của một bức ảnh là một góc ảnh, còn bạn muốn quay bức ảnh quanh tâm của nó.
