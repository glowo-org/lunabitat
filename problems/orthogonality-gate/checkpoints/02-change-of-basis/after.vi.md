## Kết quả cho thấy gì

Đặt hai cạnh vào các cột của một ma trận $E$. Nó biến toạ độ tấm đánh dấu (marker) thành độ dời (offset) tính bằng điểm ảnh, và nghịch đảo của nó dẫn ngược lại:

$$
E = {{ k2.E | tex }} \qquad E^{-1} = {{ k2.Einv | tex }}
$$

Trên tấm đánh dấu, ánh xạ có ma trận $D$. Các cột của nó là hai điểm mà đề bài nêu ra:

$$
D = {{ map.D | tex }}
$$

Một độ dời tính bằng điểm ảnh không ở trong toạ độ tấm đánh dấu, nên $D$ không thể tác động thẳng lên nó. Ánh xạ đi qua ba bước: $E^{-1}$ biến độ dời thành toạ độ tấm đánh dấu, $D$ tác động ở đó, và $E$ biến kết quả trở lại thành điểm ảnh.

$$
M = E\,D\,E^{-1} = {{ k2.ED | tex }} {{ k2.Einv | tex }} = {{ k2.M | tex }}
$$

Ma trận đầu tiên của tích này là $ED$.

![Tấm đánh dấu trước ánh xạ (nét đứt, xám) và sau ánh xạ (tím). Lá cờ là một phần của bức tranh mà ứng dụng vẽ; nó cho thấy bức tranh nằm theo hướng nào. Xanh lam và cam: chỗ hai cạnh rơi vào, $M e_1$ và $M e_2$.](figure:map_in_image)

Hãy thử $M$ trên hai cạnh. $M e_1 = ({{ k2.Me1 | join(", ") }})$, và đó là ${{ k2.lands[0] }}$. $M e_2 = ({{ k2.Me2 | join(", ") }})$, và đó là ${{ k2.lands[1] }}$.

{% if map.kind == "turn" -%}
Trên tấm đánh dấu, đây là phép xoay một phần tư vòng. Trong ảnh thì không phải: $M$ không phải là một ma trận quay. Nó đưa mỗi cạnh tới đường thẳng của cạnh kia, và trong ảnh hai cạnh không vuông góc với nhau.
{%- elif map.kind == "mirror" -%}
Trên tấm đánh dấu, cạnh bị lật vuông góc với đường gương. Trong ảnh thì không, nên $M$ là một phép soi gương nghiêng: nó lật dọc theo ${{ "e_2" if map.D[0][0] == 1 else "e_1" }}$, chứ không lật thẳng góc qua đường gương.
{%- elif map.kind == "swap" -%}
Đường viền của tấm đánh dấu rơi đúng vào chính nó. Lá cờ và hai màu cho thấy điều đã xảy ra: hai cạnh đã đổi chỗ cho nhau. Dù vậy, $M$ không phải là $D$: bốn con số của một ánh xạ phụ thuộc vào cơ sở mà bạn dùng để viết nó.
{%- else -%}
Trong toạ độ tấm đánh dấu, ma trận của ánh xạ là ma trận đường chéo: mỗi cạnh chỉ được nhân với một số. $M$ không phải ma trận đường chéo, mà nó vẫn làm đúng việc đó: bốn con số của một ánh xạ phụ thuộc vào cơ sở mà bạn dùng để viết nó.
{%- endif %}

Đổi chỗ $E$ và $E^{-1}$ cho nhau, bạn được một ma trận khác:

$$
E^{-1} D\,E = {{ k2.other | tex }}
$$

Nó không qua được phép thử: nó đưa $e_1$ tới $\left({{ k2.other_e1 | join(", ") }}\right)$, và đó không phải là ${{ k2.lands[0] }}$.

## Vectơ $w$

Tính bằng điểm ảnh, $w = E\,{{ w | tex }} = {{ k2.pix | tex }}$. Toạ độ $c'$ của nó trên tấm đánh dấu thứ hai là các số sao cho $F c' = w$, trong đó $F$ có các cột $f_1$ và $f_2$:

$$
c' = F^{-1} E\,{{ w | tex }} = {{ k2.Finv | tex }} {{ k2.pix | tex }} = {{ k2.c2 | tex }}
$$

![Cùng mũi tên $w$ trên hai lưới. Trái: lưới của $e_1$ và $e_2$, và đường đi ${{ k2.w_recipe }}$. Phải: lưới của $f_1$ và $f_2$, và đường đi ${{ k2.c2_recipe }}$.{% if k2.parts %} Mũi tên ngắn là một phần của một cạnh.{% endif %}](figure:same_vector)

Mũi tên trong hai hình là một. Chỉ có lưới bên dưới nó thay đổi, và toạ độ của nó thay đổi theo lưới. Điểm ảnh là bước trung gian giữa hai tấm đánh dấu: $E$ dẫn từ tấm đánh dấu của bạn ra ảnh, và $F^{-1}$ dẫn từ ảnh vào tấm đánh dấu thứ hai.

Nếu checkpoint này khó hơn mức đáng lẽ, bài luyện tập dành cho nó là *Same Map, Other Axes*.

## Tiếp theo

Cho tới giờ tấm đánh dấu vẫn phẳng, chỉ là một hình trong ảnh. Tiếp theo, nó có một vị trí trong không gian.
