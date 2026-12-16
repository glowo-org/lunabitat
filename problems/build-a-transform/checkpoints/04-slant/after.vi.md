## Một mũi tên đứng yên, một mũi tên trượt

![Phép trượt của bạn trên hình vuông đơn vị (nét đứt): $Se_1$ và $Se_2$ là nơi $e_1$ và $e_2$ rơi tới. Mũi tên xám là đoạn trượt, dài $k$.](figure:basis_slides)

{% if slant.axis == "x" -%}
Hãy nhìn hai mũi tên. $e_1$ nằm trên trục $x$, trục mà phép trượt để yên, nên nó đứng ở $(1, 0)$. $e_2 = (0, 1)$ có $y = 1$, nên nó trượt đi $k$ và rơi vào $(k, 1)$. Dù hệ số là bao nhiêu, một phép trượt dọc $x$ có ma trận

$$
\begin{bmatrix} 1 & k \\ 0 & 1 \end{bmatrix}
$$
{%- else -%}
Hãy nhìn hai mũi tên. $e_2$ nằm trên trục $y$, trục mà phép trượt để yên, nên nó đứng ở $(0, 1)$. $e_1 = (1, 0)$ có $x = 1$, nên nó trượt đi $k$ và rơi vào $(1, k)$. Dù hệ số là bao nhiêu, một phép trượt dọc $y$ có ma trận

$$
\begin{bmatrix} 1 & 0 \\ k & 1 \end{bmatrix}
$$
{%- endif %}

## Hệ số

{% if slant.axis == "x" -%}
Đầu mút của nét chữ, $T = ({{ slant.tip | join(", ") }})$, có $y = {{ slant.tip[1] }}$, nên nó trượt đi $k$ nhân ${{ slant.show.across }}$. Để tới được trục $y$, nó phải trượt đi ${{ slant.show.need }}$:
{%- else -%}
Đầu mút của đường chân chữ, $T = ({{ slant.tip | join(", ") }})$, có $x = {{ slant.tip[0] }}$, nên nó trượt đi $k$ nhân ${{ slant.show.across }}$. Để tới được trục $x$, nó phải trượt đi ${{ slant.show.need }}$:
{%- endif %}

$$
k \cdot {{ slant.show.across }} = {{ slant.show.need }} \qquad k = {{ slant.show.k }}
$$

$$
S = {{ slant.show.S | tex }}
$$

{% if slant.axis == "x" -%}
Hệ số là độ trượt theo $x$ cho mỗi đơn vị $y$. Nét chữ lệch khỏi phương thẳng đứng ${{ slant.show.lean }}$ đơn vị cho mỗi đơn vị $y$, và phép trượt lấy lại đúng phần đó. Nên giờ nét chữ kết thúc ở ${{ slant.show.landed }}$.{% if slant.frame == "image" %} Trên màn hình, nét chữ đi lên, nên $y$ của nó âm, và dấu trừ đó đi vào hệ số.{% endif %}
{%- else -%}
Hệ số là độ trượt theo $y$ cho mỗi đơn vị $x$. Đường chân chữ lệch khỏi phương nằm ngang ${{ slant.show.lean }}$ đơn vị cho mỗi đơn vị $x$, và phép trượt lấy lại đúng phần đó. Nên giờ đường chân chữ kết thúc ở ${{ slant.show.landed }}$.
{%- endif %}

Điểm của bạn là $Q = {{ slant.show.on_basis }}$, và nó rơi vào

$$
S\,Q = {{ slant.show.on_columns }} = {{ slant.show.image | tex }}
$$

![Bên trái: chữ viết và $Q$ trước phép trượt. Bên phải: sau phép trượt, {% if slant.axis == "x" %}các nét đứng thẳng{% else %}đường chân chữ nằm ngang{% endif %}, và $Q$ đã di chuyển tới $SQ$.](figure:deskew)

## Ba lỗi dễ mắc

**Hệ số ở góc kia.** Ma trận

$$
{{ slant.show.transposed | tex }}
$$

là một phép trượt dọc trục ${{ slant.other_axis }}$. Các cột của nó nói lên điều đó: nó để $e_{{ 2 if slant.axis == "x" else 1 }}$ đứng yên và đẩy $e_{{ 1 if slant.axis == "x" else 2 }}$ ra khỏi trục ${{ slant.axis }}$, chính là trục mà phép trượt của bạn để yên. Nó sẽ đưa điểm của bạn tới ${{ slant.show.slid }}$. Bạn không cần học thuộc góc nào chứa hệ số: hãy hỏi vectơ cơ sở nào di chuyển, rồi viết điểm rơi của nó vào cột của nó.

**Dấu.** ${{ slant.show.minus_k }}$ là độ nghiêng mà {{ "nét chữ" if slant.axis == "x" else "đường chân chữ" }} vốn đã có, và phép trượt phải hoàn tác nó. Với hệ số đó, $T$ trượt sai chiều và rơi vào ${{ slant.show.doubled }}$, xa trục gấp đôi lúc trước.

**Tỉ số bị lộn ngược.** {% if slant.axis == "x" %}Hệ số là độ trượt theo $x$ cho mỗi đơn vị $y$, nên $y$ của $T$ nằm dưới gạch phân số.{% else %}Hệ số là độ trượt theo $y$ cho mỗi đơn vị $x$, nên $x$ của $T$ nằm dưới gạch phân số.{% endif %} Với ${{ slant.show.upside }}$, $T$ rơi vào ${{ slant.show.flipped }}$.

## Phép trượt giữ được gì

{% if slant.axis == "x" -%}
Nét chữ lúc đầu dài ${{ slant.show.length }}$ và giờ dài ${{ slant.show.kept }}$: phép trượt làm đổi độ dài, và cả góc nữa. Nhưng phép trượt dọc $x$ không đổi toạ độ $y$ nào, nên mọi chữ cái giữ nguyên chiều cao và đường chân chữ ở nguyên chỗ cũ. Một phép quay cũng có thể dựng nét chữ đứng thẳng, nhưng nó sẽ làm đường chân chữ nghiêng đi đúng một góc như vậy. Đó là lý do chữ viết nghiêng được nắn bằng phép trượt chứ không bằng phép quay.
{%- else -%}
Đường chân chữ lúc đầu dài ${{ slant.show.length }}$ và giờ dài ${{ slant.show.kept }}$: phép trượt làm đổi độ dài, và cả góc nữa. Nhưng phép trượt dọc $y$ không đổi toạ độ $x$ nào, nên các nét dọc vẫn đứng thẳng và mọi chữ cái giữ nguyên vị trí dọc theo dòng. Một phép quay cũng có thể làm đường chân chữ nằm ngang, nhưng nó sẽ làm các nét dọc nghiêng đi đúng một góc như vậy.
{%- endif %}

![Cùng một đoạn chữ viết được nắn thẳng theo hai cách: bằng phép trượt của bạn (trái) và bằng một phép quay (phải). {% if slant.axis == "x" %}Phép trượt giữ đường chân chữ (xám) nằm ngang; phép quay làm nó nghiêng.{% else %}Phép trượt giữ các nét đứng thẳng; phép quay làm chúng nghiêng.{% endif %}](figure:shear_or_turn)

Tuy vậy, phép trượt giữ nguyên diện tích: hình vuông đơn vị thành một hình bình hành có cùng đáy và cùng chiều cao. Phép quay và phép đối xứng giữ nguyên độ dài, góc và diện tích. Phép co giãn của checkpoint 3 chỉ giữ nguyên góc.

Hãy thử bên dưới: công cụ bắt đầu với $S$ của bạn, trên một {% if slant.axis == "x" %}nét{% else %}đoạn đường chân chữ{% endif %} của chữ viết, vẽ nhỏ hơn. Kéo {% if slant.axis == "x" %}đầu mũi tên cam về lại $(0, 1)$, chỗ $e_2$ từng ở{% else %}đầu mũi tên xanh dương về lại $(1, 0)$, chỗ $e_1$ từng ở{% endif %}, và độ nghiêng quay trở lại.

![$S$ của bạn như một ánh xạ của {% if slant.frame == "paper" %}tờ giấy{% else %}bản scan{% endif %}, $y$ {{ words.slant_y }}. Mũi tên xanh dương là nơi $e_1$ rơi tới, mũi tên cam là nơi $e_2$ rơi tới.](figure:deskew_widget)

<!-- page -->

## Thị giác máy tính dựng và đọc ma trận theo cách này ở đâu

**Tăng cường dữ liệu (data augmentation).** Trước một bước huấn luyện, quy trình chọn một góc ngẫu nhiên, có thể thêm một phép lật, đôi khi một phép trượt nhỏ và một phép co giãn. Nó dựng ma trận của từng phép từ chỗ ánh xạ đưa $e_1$ và $e_2$ tới, như bạn đã làm. Bức ảnh được lấy mẫu lại (resample) qua ma trận (*Affine Warp* làm phần đó, với một ma trận được cho sẵn), và mọi nhãn tạo từ các điểm đều đi qua cùng ma trận đó.

**Đọc một ước lượng.** Khi một bộ theo dõi hay một bộ so khớp (matcher) khớp một phép đồng dạng (similarity transform), đáp án của nó là ma trận của checkpoint 3 cộng thêm một phép tịnh tiến. Hệ số co giãn là độ dài của cột đầu, còn góc là `atan2(b, a)`. Các điểm đặc trưng (keypoint) kiểu SIFT đều mang theo một kích thước và một hướng, nên chỉ một cặp ghép đã gợi ra cả hai con số: tỉ số của hai kích thước, và hiệu của hai hướng.

**Nắn thẳng.** Checkpoint 4 đo độ nghiêng trên một nét chữ. Một bộ nhận dạng chữ số viết tay đo nó trên cả bức ảnh, bằng các mô-men bậc hai (second moments) của *Blob Centroid and Orientation*: nó trượt dọc $x$ với hệ số $-\mu_{11} / \mu_{02}$. Với một nét duy nhất từ gốc tới $(c, h)$, hệ số đó là $-c / h$, đúng hệ số làm nét chữ đứng thẳng. Chỉnh nghiêng (deskew) chữ số theo cách này là một bước kinh điển trước khi nhận dạng.

**Chiều của $y$.** Ảnh có $y$ hướng xuống; giấy kẻ ô và phần lớn sách giáo khoa có $y$ hướng lên. Cùng một ma trận quay theo một chiều với mắt nhìn ở trường hợp đầu, và theo chiều kia ở trường hợp sau. Các thư viện cũng khác nhau ở chỗ chiều nào được gọi là góc dương. Kiểm tra chỉ tốn một phép nhân: đưa $e_1$ qua ma trận và xem nó rơi vào đâu.

Dù là phép biến đổi nào, hai câu hỏi vẫn như cũ: $e_1$ đi đâu, và $e_2$ đi đâu? Đặt hai câu trả lời cạnh nhau, bạn có ma trận. Bài này chưa nói tới việc làm phép biến đổi này nối tiếp phép biến đổi kia, và việc quay quanh một điểm không phải gốc toạ độ. Cả hai sẽ đến sau trong khối này.
