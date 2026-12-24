## Phép chia trở thành nghịch đảo

Hai mẫu của bạn không nằm trên cùng một đường thẳng, nên $A^\top A$ có nghịch đảo. Dùng nó để giải hệ phương trình chuẩn (normal equations), rồi nhân với $A$ để có mảnh ảnh khớp:

$$
p = A\,w = A\,(A^\top A)^{-1} A^\top\,b
$$

Một lần nữa, mọi thứ đứng trước $b$ chỉ được tạo từ các mẫu:

$$
P = A\,(A^\top A)^{-1} A^\top
$$

Nếu chỉ có một cột thì $A^\top A$ là con số $a^\top a$, và đây chính là ma trận của checkpoint 1. Với hai cột của bạn:

$$
A^\top A = {{ k2.N | tex }} \qquad (A^\top A)^{-1} = \frac{1}{ {{ k2.det }} }{{ k2.adj | tex }}
$$

$$
P = \frac{1}{ {{ k2.det }} }{{ k2.raw | tex }}{% if k2.det != k2.P_den %} = \frac{1}{ {{ k2.P_den }} }{{ k2.P_num | tex }}{% endif %}
$$

$$
p = P\,b = {{ k2.p | tex }} \qquad e = b - p = {{ k2.e | tex }}
$$

![Mảnh ảnh $b$ của bạn, hình chiếu $p$ (xanh lá) của nó lên mặt phẳng của các mẫu, và phần dư $e$ (tím) vuông góc với mặt phẳng đó.](figure:two_foot)

## Sao không chiếu lên từng mẫu một?

Bạn có thể chiếu lên $a_1$, chiếu lên $a_2$ như ở checkpoint 1, rồi cộng hai hình chiếu lại. Với mảnh ảnh của bạn, cách đó cho $({{ k2.separate | join(',\\ ') }})$, chứ không phải $p = ({{ k2.p | join(',\\ ') }})$.

![Trái: hai hướng không vuông góc với nhau, hai hình chiếu của $v$ cộng lại ra mũi tên đỏ, không phải $v$. Phải: hai hướng vuông góc, hai hình chiếu cộng lại đúng bằng $v$.](figure:separate_fails)

Hai mẫu của bạn không vuông góc với nhau: $a_1 \cdot a_2 = {{ k2.a1a2 }}$. Mẫu này chứa một phần của mẫu kia, nên hai hình chiếu chồng lấn nhau. Con số ${{ k2.a1a2 }}$ nằm ngoài đường chéo của $A^\top A$, và chính ma trận nghịch đảo sửa lại chỗ chồng lấn đó.

## Tiếp theo

Nếu hai cột vuông góc với nhau thì chẳng có gì phải sửa. Checkpoint tiếp theo tìm hai cột như vậy cho cùng mặt phẳng này.
