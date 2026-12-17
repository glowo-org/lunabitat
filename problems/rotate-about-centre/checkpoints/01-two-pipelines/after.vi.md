## Bước tác động trước đứng bên phải

{% set one = two.show.pipe1 %}{% set other = two.show.pipe2 -%}
Hãy theo một điểm $x$ qua quy trình 1. {{ words.pipe1_first | capitalize }} đến trước, nên $x$ trở thành ${{ one.first_name }}x$. Rồi {{ words.pipe1_last }} tác động lên kết quả đó: ${{ one.last_name }}({{ one.first_name }}x)$. Quy tắc $(AB)x = A(Bx)$ nói rằng đây là $({{ one.last_name }}{{ one.first_name }})x$:

$$
M_1 = {{ one.product }} = {{ one.left | tex }} {{ one.right | tex }} = {{ one.M | tex }}
$$

![Quy trình 1, từng bước một, trên hình vuông đơn vị và chữ F (nét đứt: trước bước đó). Ở cuối, mũi tên xanh dương và mũi tên cam là các cột của $M_1$.](figure:pipeline_1)

Quy trình 2 làm {{ words.pipe2_first }} trước, nên ma trận của nó là tích kia:

$$
M_2 = {{ other.product }} = {{ other.left | tex }} {{ other.right | tex }} = {{ other.M | tex }}
$$

![Quy trình 2, trong cùng khung.](figure:pipeline_2)

Vậy một tích gọi tên các bước của nó từ phải sang trái: bước cuối ở bên trái, bước đầu ở bên phải. Lý do rất đơn giản. Vectơ đứng bên phải, nên ma trận đứng sát nó là ma trận chạm tới nó trước.

## Điểm mốc của bạn

Quy trình 1 đưa $K = ({{ two.K | join(", ") }})$ tới ${{ one.first_name }}K = ({{ one.step | join(", ") }})$, rồi {{ words.pipe1_last }} đưa điểm đó tới $({{ one.end | join(", ") }})$. Quy trình 2 đưa $K$ tới ${{ other.first_name }}K = ({{ other.step | join(", ") }})$, rồi {{ words.pipe2_last }} đưa điểm đó tới $({{ other.end | join(", ") }})$. Cùng một điểm, cùng hai bước, hai nơi khác nhau.

![$K$ (rỗng) qua quy trình 1 (mũi tên liền) và quy trình 2 (mũi tên nét đứt).](figure:keypoint)

## Hai thứ tự làm gì với một hình vuông

Hãy nhìn hình cuối của mỗi quy trình. Hình vuông đơn vị có hai cạnh $e_1$ và $e_2$, và các cột của một ma trận là nơi hai cạnh đó rơi tới.

**Kéo giãn trước** (quy trình {{ two.show.stretch_first }}). Hình vuông trở thành một hình chữ nhật rộng {{ two.a }} và cao {{ two.b }}, và phép quay xoay hình chữ nhật đó mà không đổi hình dạng của nó. Các cột của $R\,S$ là $({{ two.show.RS_columns[0] | join(", ") }})$ và $({{ two.show.RS_columns[1] | join(", ") }})$. Tích vô hướng của chúng bằng 0: góc vẫn là góc vuông, và các cạnh vẫn dài {{ two.a }} và {{ two.b }}.

{% if two.kind == "quarter" -%}
**Quay trước** (quy trình {{ two.show.rotation_first }}). Hình vuông được xoay, rồi phép kéo giãn kéo dọc theo trục $x$ và trục $y$. Sau một phần tư vòng, các cạnh của hình vuông lại nằm dọc theo hai trục đó, nên kết quả lại là một hình chữ nhật. Nhưng các cạnh đã đổi vai: cạnh lúc đầu là $e_1$ giờ đứng thẳng, ở chỗ phép kéo giãn nhân với {{ two.b }}, chứ không phải {{ two.a }}. Các cột của $S\,R$ là $({{ two.show.SR_columns[0] | join(", ") }})$ và $({{ two.show.SR_columns[1] | join(", ") }})$: một hình chữ nhật rộng {{ two.a }} và cao {{ two.b }}. Quy trình {{ two.show.stretch_first }} kết thúc với một hình rộng {{ two.b }} và cao {{ two.a }}.

Phép quay một phần tư vòng là trường hợp dễ. Với một phép quay không phải bội của một phần tư vòng, phép kéo giãn sẽ gặp một hình vuông bị nghiêng và kéo méo nó: "quay trước" sẽ cho một hình bình hành không còn góc vuông nào.
{%- else -%}
**Quay trước** (quy trình {{ two.show.rotation_first }}). Hình vuông được xoay, rồi phép kéo giãn kéo dọc theo trục $x$ và trục $y$, mà hai trục này không còn là hướng các cạnh của nó nữa. Các cột của $S\,R$ là $({{ two.show.SR_columns[0] | join(", ") }})$ và $({{ two.show.SR_columns[1] | join(", ") }})$, và tích vô hướng của chúng là ${{ two.show.SR_dot }}$, không phải 0. Góc vuông đã mất: hình vuông bị nghiêng đã thành một hình bình hành, một hình mà không phép quay nào của một hình chữ nhật cho ra được.
{%- endif %}

Vậy hai thứ tự không dẫn tới cùng một kết quả. "Kéo giãn rồi quay" xoay một bức hình đã bị kéo giãn. "Quay rồi kéo giãn" kéo giãn một bức hình đã bị xoay, dọc theo những trục mà bức hình không còn chung hướng nữa.

## Khi thứ tự không quan trọng

Có vài cặp ma trận đổi chỗ được. Chúng là ngoại lệ, nên biết chúng sẽ có ích.

- Một phép co giãn **đều** (uniform scale) nhân $x$ và $y$ với cùng một số $k$. Ma trận của nó là $k$ lần ma trận đơn vị, và $(kI)A = kA = A(kI)$ với mọi ma trận $A$. Vậy phóng to và quay có thể đến theo thứ tự nào cũng được.
- Hai phép quay của mặt phẳng quanh gốc toạ độ: quay một góc $\alpha$ và quay một góc $\beta$ cho ra phép quay một góc $\alpha + \beta$, theo thứ tự nào cũng vậy.
- Hai phép kéo giãn dọc theo cùng các trục.

$S$ của bạn không thuộc trường hợp nào ở trên khi đứng cạnh $R$, vì nó kéo giãn $x$ và $y$ theo hai mức khác nhau. Khi một quy trình có một phép kéo giãn không đều, một phép trượt (shear) hay một phép đối xứng (mirror) đứng cạnh một phép quay, hãy nhân các ma trận của nó theo thứ tự các bước chạy, với bước đầu tiên ở bên phải.

## Tiếp theo

Mọi ánh xạ cho tới giờ đều giữ gốc toạ độ đứng yên, vì một ma trận nhân với vectơ không thì ra vectơ không. Đó là một giới hạn thật sự. Gốc toạ độ của một bức ảnh là một góc ảnh, còn bạn muốn xoay bức ảnh quanh tâm của nó.
