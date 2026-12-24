## Chuyển sang, áp dụng, chuyển về

Bạn biết ánh xạ trong toạ độ tấm đánh dấu (marker), dưới dạng một ma trận $D$: các cột của nó là những điểm mà $(1, 0)$ và $(0, 1)$ đi tới. Còn độ dời (offset) thì tính bằng điểm ảnh. Nối hai bên với nhau là ma trận $E$, có hai cột là hai cạnh của bạn. $E$ đổi toạ độ tấm đánh dấu ra điểm ảnh, và $E^{-1}$ đổi điểm ảnh ra toạ độ tấm đánh dấu:

$$
D = {{ map.D | tex }} \qquad E = {{ k2.E | tex }} \qquad E^{-1} = {{ k2.Einv | tex }}
$$

Vậy một độ dời đi qua ba bước, đọc từ phải sang trái: $E^{-1}$ chuyển nó sang toạ độ tấm đánh dấu, $D$ tác động lên nó, rồi $E$ chuyển kết quả về điểm ảnh.

$$
M = E\,D\,E^{-1} = {{ k2.M | tex }}
$$

![Tấm đánh dấu trước ánh xạ (nét đứt, xám) và sau ánh xạ (tím), với một lá cờ cho thấy bức tranh nằm theo chiều nào.](figure:map_in_image)

Vectơ $w$ cũng được chuyển hai lần, chỉ khác là ở giữa không có gì tác động lên nó. $E$ dẫn từ tấm đánh dấu của bạn ra điểm ảnh. Gọi $F$ là ma trận có hai cột $f_1$ và $f_2$, thì $F^{-1}$ dẫn từ điểm ảnh vào tấm đánh dấu thứ hai:

$$
c' = F^{-1} E\,{{ w | tex }} = {{ k2.Finv | tex }} {{ k2.pix | tex }} = {{ k2.c2 | tex }}
$$

Lỗi hay gặp ở đây là đặt $E$ và $E^{-1}$ đổi chỗ cho nhau trong $M$. Chỉ cần thử một cạnh là thấy: ánh xạ đưa $e_1$ tới ${{ k2.lands }}$. $M$ của bạn làm đúng như vậy, vì $M e_1 = ({{ k2.Me1 | join(", ") }})$. Còn $E^{-1} D\,E$ lại đưa $e_1$ tới $\left({{ k2.other_e1 | join(", ") }}\right)$.

Nếu checkpoint này khó hơn mức đáng lẽ, bài luyện tập dành cho nó là *Same Map, Other Axes*.

## Tiếp theo

Cho tới giờ, tấm đánh dấu chỉ là một hình phẳng trong ảnh. Tiếp theo, nó có chỗ đứng trong không gian.
