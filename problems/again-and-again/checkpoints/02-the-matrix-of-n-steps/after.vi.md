{%- set s = st -%}
## n bước là hai luỹ thừa

Từ $\lambda^2 - {{ s.trace }}\,\lambda + {{ s.det }} = 0$, $S$ có hai trị riêng (eigenvalue) là ${{ s.l1 }}$ và ${{ s.l2 }}$. Các vectơ riêng (eigenvector) tương ứng là các cột của $V$, còn các trị riêng nằm trên đường chéo của $\Lambda$:

$$
V = {{ s.V | tex }} \qquad \Lambda = {{ s.L | tex }} \qquad S = V \Lambda V^{-1}
$$

Hãy đọc $S$ từ phải sang trái: $V^{-1}$ dẫn vào cơ sở gồm các vectơ riêng, $\Lambda$ nhân mỗi toạ độ với trị riêng của nó, và $V$ dẫn trở ra. Đây chính là $P D P^{-1}$ của *Same Map, Other Axes*. Giờ hãy đi hai bước:

$$
S^2 = V \Lambda V^{-1}\, V \Lambda V^{-1} = V \Lambda^2 V^{-1}
$$

$V^{-1} V$ ở giữa là ma trận đơn vị. Ở mỗi bước tiếp theo nó cũng biến mất như vậy, nên

$$
S^{ {{ s.n }} } = V \Lambda^{ {{ s.n }} } V^{-1} = {{ s.V | tex }} {{ s.powers | tex }} {{ s.Vinv | tex }}
$$

$$
S^{ {{ s.n }} } = {{ s.formula | tex }} \approx {{ s.decimal | tex }}
$$

Số bước chỉ xuất hiện ở số mũ của hai con số: tính $S^{100}$ không tốn công hơn tính $S^{ {{ s.n }} }$.

![Vật trong đề bài, cho tới khung hình {{ s.n }}. Phần tử trên cùng bên trái của $S^{ {{ s.n }} }$ cho biết lúc đó nó ở đâu: cách điểm giữa ${{ s.start }} \cdot {{ s.decimal[0][0] }} \approx {{ s.offset_n }}$ điểm ảnh.](figure:pulled_back)

## Về lâu dài

Với máy ảnh của bạn, cả hai luỹ thừa đều tiến về 0, nên mọi trạng thái cuối cùng đều về $(0, 0)$. Luỹ thừa của trị riêng nhỏ hơn mất đi nhanh hơn. Vì vậy, về lâu dài, mỗi khung hình nhân trạng thái của vật ở trên với khoảng ${{ s.l1 }}$: trị riêng lớn hơn quyết định.

## Không phải từng phần tử một

Lỗi hay gặp là lấy luỹ thừa bậc {{ s.n }} của từng phần tử của $S$. Khi đó hai số 1 ở hàng trên vẫn là 1, trong khi $S^{ {{ s.n }} }$ của bạn có ${{ s.decimal[0][0] }}$ và ${{ s.decimal[0][1] }}$ ở đó. Lấy luỹ thừa từng phần tử dùng được cho một ma trận đường chéo như $\Lambda$, nhưng không dùng được cho $S$.

## Tiếp theo

Ý tưởng này cũng dùng được cho một bức ảnh: làm mờ, hết lượt này đến lượt khác.
