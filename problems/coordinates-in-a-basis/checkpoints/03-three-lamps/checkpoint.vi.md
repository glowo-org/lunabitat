---
title: Ba ngọn đèn
label_c: "{% if light == 'forward' %}Toạ độ $c$ của ngọn đèn $l = {{ target | tex }}$ trong cơ sở $l_1 = {{ lamps[0] | tex }}$, $l_2 = {{ lamps[1] | tex }}$, $l_3 = {{ lamps[2] | tex }}${% else %}Toạ độ $c$ của bức ảnh $P = {{ shot | tex }}$ trong cơ sở $P_1 = {{ photos[0] | tex }}$, $P_2 = {{ photos[1] | tex }}$, $P_3 = {{ photos[2] | tex }}$, tức là $P = c_1 P_1 + c_2 P_2 + c_3 P_3${% endif %}: $c_1$ ở ô trên, $c_2$ ở ô giữa, $c_3$ ở ô dưới"
label_out: "{% if light == 'forward' %}Bức ảnh dưới ngọn đèn $l$, với các bức ảnh $P_1 = {{ photos[0] | tex }}$, $P_2 = {{ photos[1] | tex }}$, $P_3 = {{ photos[2] | tex }}$ của các ngọn đèn $l_1$, $l_2$, $l_3$: bốn điểm ảnh của nó, đặt như trong các bức ảnh{% else %}Ngọn đèn $l$ đã cho ra bức ảnh $P$, với các ngọn đèn $l_1 = {{ lamps[0] | tex }}$, $l_2 = {{ lamps[1] | tex }}$, $l_3 = {{ lamps[2] | tex }}$ của các bức ảnh $P_1$, $P_2$, $P_3$: $x$ của nó ở ô trên, $y$ ở ô giữa, $z$ ở ô dưới{% endif %}"
---
Một vật có bề mặt nhám, không bóng (matte) nằm trên bàn: một viên sỏi, một bức tượng đất sét. Một máy ảnh phía trên nó đứng yên. Bạn bật một ngọn đèn và chụp một bức ảnh. Bạn dời đèn đi và chụp một bức nữa. Về sau bạn muốn có bức ảnh dưới một ngọn đèn mà bạn chưa hề bật.

*Chiếu sáng lại dựa trên ảnh (image-based relighting)* tạo ra bức ảnh đó từ những bức bạn đã có. Nó không cần biết hình dạng của vật. Nó cần một cơ sở.

## Một ngọn đèn là một vectơ

Hãy mô tả một ngọn đèn bằng một vectơ $l$ có ba phần tử. Nó chỉ từ vật về phía ngọn đèn, và độ dài của nó là cường độ của đèn. Trục $x$ và trục $y$ nằm trên mặt bàn, còn $z$ hướng lên. Một ngọn đèn mạnh gấp đôi ở cùng chỗ đó là $2\,l$.

## Bề mặt nhám cộng các ngọn đèn của nó

Hãy nhìn một điểm ảnh. Nó thấy một mảnh nhỏ của vật. Mảnh đó trông sáng đến đâu thì tuỳ vào màu sơn của nó, và vào việc nó quay về phía ngọn đèn thế nào. Với bề mặt nhám, quy tắc rất đơn giản. Mảnh đó có một vectơ $m$ của riêng nó: vectơ này chỉ thẳng ra khỏi bề mặt, và độ dài của nó là độ sáng của màu sơn. Khi đó

$$
\text{độ sáng của điểm ảnh} = m \cdot l
$$

Bạn không bao giờ được biết $m$. Chỉ có dạng của quy tắc là quan trọng: nó là một tích vô hướng với $l$. Vì thế khi bạn nhân ngọn đèn với một số, điểm ảnh cũng được nhân theo, và khi bạn cộng hai vectơ đèn, điểm ảnh cộng hai độ sáng. Điều đó đúng với mọi điểm ảnh, nên nó đúng với cả bức ảnh:

$$
\text{bức ảnh dưới } c_1\,l_1 + c_2\,l_2 + c_3\,l_3 \quad \text{là} \quad c_1\,P_1 + c_2\,P_2 + c_3\,P_3
$$

Ở đây $P_1$, $P_2$ và $P_3$ là các bức ảnh dưới các ngọn đèn $l_1$, $l_2$ và $l_3$. Ảnh được nhân với một số và cộng với nhau theo từng điểm ảnh, như vectơ theo từng phần tử. Trong checkpoint này một bức ảnh chỉ có bốn điểm ảnh, hai hàng, mỗi hàng hai điểm, nên một bức ảnh là một vectơ có bốn phần tử, được viết thành hình vuông.

![Một ví dụ với hai ngọn đèn. Bức ảnh dưới ngọn đèn $2\,l_1 - l_2$ là $2\,P_1 - P_2$, theo từng điểm ảnh: điểm ảnh trên cùng bên trái là $2 \cdot 2 - 1 = 3$.](figure:example_relight)

Hãy nhìn dấu trừ trong ví dụ. Không ngọn đèn nào có cường độ âm. Nhưng một bức ảnh thì trừ đi được, và kết quả là một bức ảnh thật: bức ảnh dưới ngọn đèn $2\,l_1 - l_2$.

Quy tắc này có giới hạn. Một mảnh quay lưng lại với ngọn đèn thì nằm trong bóng tối: độ sáng của nó là 0, chứ không âm. Và một bề mặt bóng loáng thì hoàn toàn không theo quy tắc này. Trong checkpoint này mọi ngọn đèn đều chiếu sáng mọi điểm ảnh, và không bề mặt nào bóng loáng.

<!-- page -->

## Ba ngọn đèn là một cơ sở của không gian

Vậy bức ảnh dưới một ngọn đèn mới được biết ngay khi ngọn đèn đó là một tổ hợp của các ngọn đèn của bạn. Những ngọn đèn nào là tổ hợp như vậy? Nếu ba vectơ đèn của bạn là một **cơ sở của không gian**, thì tất cả.

Ba vectơ của không gian là một cơ sở khi chúng độc lập tuyến tính: không có vòng kín, nên không vectơ nào nằm trong mặt phẳng của hai vectơ kia. Khi đó mọi vectơ $l$ của không gian có đúng một cách đi:

$$
c_1\,l_1 + c_2\,l_2 + c_3\,l_3 = l \qquad \text{hay} \qquad Lc = l
$$

Ma trận $L$ có ba ngọn đèn làm các cột. Đây là một hệ ba phương trình với ba ẩn, và bạn giải nó bằng phép khử, như trong *Three Matches, One Affine Map*.
{% if light == 'forward' %}
## Nhiệm vụ

Ba ngọn đèn của bạn:

$$
l_1 = {{ lamps[0] | tex }} \qquad l_2 = {{ lamps[1] | tex }} \qquad l_3 = {{ lamps[2] | tex }}
$$

![Ba ngọn đèn của bạn phía trên mặt bàn, và ngọn đèn thứ tư $l$. Vật nằm ở gốc toạ độ. Các đường nét đứt đi từ các ngọn đèn thẳng xuống mặt bàn.](figure:your_lamps)

Các bức ảnh chúng cho ra:

$$
P_1 = {{ photos[0] | tex }} \qquad P_2 = {{ photos[1] | tex }} \qquad P_3 = {{ photos[2] | tex }}
$$

![Ba bức ảnh của bạn. Số lớn hơn là điểm ảnh sáng hơn.](figure:your_photos)

Bây giờ là ngọn đèn thứ tư:

$$
l = {{ target | tex }}
$$

1. Tìm toạ độ $c$ của $l$ trong cơ sở $l_1$, $l_2$, $l_3$.
2. Tìm bức ảnh dưới ngọn đèn $l$.

## Cần nộp

- $c$: $c_1$ ở ô trên, $c_2$ ở ô giữa, $c_3$ ở ô dưới. Phân số thì gõ đúng như nó, ví dụ `7/3`.
- Bức ảnh: bốn điểm ảnh của nó, đặt như trong các bức ảnh ở trên.
{% else %}
## Chiều ngược lại

Cũng những toạ độ ấy dẫn ngược từ một bức ảnh về ngọn đèn của nó. Có người đưa cho bạn bức ảnh thứ tư $P$ của vật, chụp bằng cùng máy ảnh đó dưới một ngọn đèn mà bạn không biết. Giả sử bạn tìm được các số sao cho

$$
P = c_1\,P_1 + c_2\,P_2 + c_3\,P_3
$$

Khi đó ngọn đèn $c_1\,l_1 + c_2\,l_2 + c_3\,l_3$ cho ra đúng bức ảnh này. Với vật của bạn thì không ngọn đèn nào khác làm được vậy, nên đó chính là ngọn đèn cần tìm.

Ba bức ảnh độc lập tuyến tính, như ba ngọn đèn. Vậy chúng cũng là một cơ sở: một cơ sở của mọi bức ảnh mà vật của bạn có thể cho ra. Các số $c$ là toạ độ của $P$ trong cơ sở đó.

Để tìm $c$, hãy xét từng điểm ảnh một. Mỗi điểm ảnh cho một phương trình: $c_1$ nhân giá trị của nó trong $P_1$, cộng $c_2$ nhân giá trị của nó trong $P_2$, cộng $c_3$ nhân giá trị của nó trong $P_3$, bằng giá trị của nó trong $P$. Bốn điểm ảnh cho bốn phương trình với ba ẩn. Một bức ảnh của một ngọn đèn thật thoả mãn cả bốn. Vậy hãy giải ba phương trình, và dùng phương trình thứ tư để kiểm tra.

## Nhiệm vụ

Ba ngọn đèn của bạn:

$$
l_1 = {{ lamps[0] | tex }} \qquad l_2 = {{ lamps[1] | tex }} \qquad l_3 = {{ lamps[2] | tex }}
$$

![Ba ngọn đèn của bạn phía trên mặt bàn. Vật nằm ở gốc toạ độ. Các đường nét đứt đi từ các ngọn đèn thẳng xuống mặt bàn.](figure:your_lamps)

Các bức ảnh chúng cho ra, và bức ảnh thứ tư:

$$
P_1 = {{ photos[0] | tex }} \qquad P_2 = {{ photos[1] | tex }} \qquad P_3 = {{ photos[2] | tex }} \qquad P = {{ shot | tex }}
$$

![Ba bức ảnh của bạn, và bức ảnh thứ tư $P$. Số lớn hơn là điểm ảnh sáng hơn.](figure:your_photos)

1. Tìm toạ độ $c$ của $P$ trong cơ sở $P_1$, $P_2$, $P_3$: các số sao cho $P = c_1\,P_1 + c_2\,P_2 + c_3\,P_3$.
2. Tìm ngọn đèn $l$ đã cho ra bức ảnh $P$.

## Cần nộp

- $c$: $c_1$ ở ô trên, $c_2$ ở ô giữa, $c_3$ ở ô dưới. Phân số thì gõ đúng như nó, ví dụ `7/3`.
- Ngọn đèn $l$: $x$ của nó ở ô trên, $y$ ở ô giữa, $z$ ở ô dưới.
{% endif %}
