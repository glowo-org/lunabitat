## Mỗi góc giữ một nửa số hạng chéo

Nhân tích ra, dạng toàn phương (quadratic form) có ba số hạng:

$$
d^\top M\, d = a\,u^2 + 2b\,uv + c\,v^2
$$

Phép dịch $(1, 0)$ chỉ để lại số hạng đầu, nên $a = {{ E10 }}$. Phép dịch $(0, 1)$ chỉ để lại số hạng cuối, nên $c = {{ E01 }}$. Tại $(1, 1)$ thì có đủ cả ba: $a + 2b + c = {{ E11 }}$. Vậy $2b = {{ sh.left_sum }} = {{ sh.left }}$, và $b = {{ sh.b }}$:

$$
M = {{ M | tex }} \qquad E(d) = {{ sh.form }}
$$

Số hạng chứa $uv$ là **số hạng chéo (cross term)**. Hệ số của nó là $2b$, vì tích trên tạo ra $b\,uv$ hai lần, mỗi góc của $M$ một lần. Tại phép dịch của bạn:

$$
E({{ d4 | join(', ') }}) = {{ sh.E4_sum }} = {{ E4 }}
$$

![Mặt cong của bạn trên mặt phẳng các phép dịch. Ba que đen là ba sai số đo được, mỗi que đứng tại phép dịch của nó, và mặt cong đi qua đỉnh của chúng. Que xanh lá là sai số mà mặt cong dự đoán tại $({{ d4 | join(', ') }})$.](figure:bowl_through_three)

Ba lần đo là đủ, vì trong mặt cong chỉ có ba con số. Mọi sai số khác đều suy ra từ chúng.

## Lỗi hay gặp: cả hệ số vào mỗi góc

Ta dễ viết cả hệ số ${{ sh.left }}$ của số hạng chéo vào mỗi góc:

$$
{{ sh.M_slip | tex }}
$$

Ma trận này tính số hạng chéo hai lần. Tại phép dịch $(1, 1)$ nó cho ${{ sh.E11_slip }}$, trong khi bạn đo được ${{ E11 }}$ ở đó.

## Tiếp theo

Số hạng chéo làm cho dạng toàn phương khó đọc. Trong tất cả các phép dịch dài một điểm ảnh, phép dịch nào cho sai số nhỏ nhất? Nhìn vào công thức thì chưa thấy được.
