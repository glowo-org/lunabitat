{%- set sh = colour.show -%}
## Ma trận nghịch đảo dẫn vào cơ sở

Các cột của $P$ là các vectơ cơ sở mới, viết theo RGB. Vì vậy $P$ nhận toạ độ và cho ra các số RGB: $x = Pc$. Bạn cần chiều ngược lại, và đó là ma trận nghịch đảo (inverse):

$$
T = P^{-1} = {{ sh.T | tex }} \qquad c = P^{-1} x = {{ sh.c | tex }}
$$

Phải tính được $P^{-1}$, ở đây là bằng cả một lần khử, thì mới đổi được toạ độ. Chiều về thì dễ. Toạ độ là một công thức pha chế, và $P$ làm theo công thức đó:

$$
x = {{ sh.recipe }}
$$

![Điểm ảnh của bạn, dựng lại từ toạ độ của nó. Phần đầu là màu xám: ba thanh bằng nhau. Hai phần sắc độ kéo các kênh ra khỏi màu xám đó, kênh thì lên, kênh thì xuống.](figure:recipe)

## Ma trận nào đi chiều nào

$P$ là "ma trận của cơ sở mới", nên ta dễ tưởng rằng nó dẫn vào cơ sở đó. Thật ra nó dẫn ra:

$$
\text{toạ độ} \ \xrightarrow{\ P\ }\ \text{RGB} \qquad\qquad \text{RGB} \ \xrightarrow{\ P^{-1}\ }\ \text{toạ độ}
$$

Nếu đưa các số RGB của mình vào $P$, bạn được $Px = ({{ sh.Px | join(", ") }})$. Đó là các số RGB ứng với toạ độ $({{ colour.x | join(", ") }})$, không phải toạ độ của điểm ảnh của bạn.

## Tiếp theo

Giờ bạn đã sang được độ sáng và sắc độ, và quay về được. Ở giữa hai bước đó, bạn có thể thay đổi điểm ảnh.
