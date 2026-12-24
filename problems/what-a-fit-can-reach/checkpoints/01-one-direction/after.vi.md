## Một cột nhân một hàng

Hãy viết hình chiếu của $b$ lên $a$ với con số đứng ở cuối, rồi dời dấu ngoặc:

$$
a\,\frac{a \cdot b}{a \cdot a} = \frac{a\,(a^\top b)}{a^\top a} = \frac{(a\,a^\top)\,b}{a^\top a}
$$

Ngoài $b$ ra, mọi thứ còn lại chỉ được tạo từ $a$. Đó chính là ma trận cần tìm:

$$
P = \frac{a\,a^\top}{a^\top a}
$$

Dưới dấu gạch là một hàng nhân một cột, cho một con số: $a^\top a = {{ k1.aa }}$. Trên dấu gạch là một cột nhân một hàng, cho cả một ma trận, với $a_i\,a_j$ ở hàng $i$, cột $j$. Vì vậy $P$ đối xứng:

$$
P = \frac{1}{ {{ k1.aa }} }{{ k1.outer | tex }}{% if k1.reduces %} = {{ k1.P | tex }}{% endif %}
$$

Mảnh ảnh của bạn tách thành

$$
P\,b = {{ k1.along_name }} = {{ k1.along | tex }} \qquad b - P\,b = {{ k1.left | tex }}
$$

![Mảnh ảnh của bạn vẽ thành một mũi tên trong không gian, mỗi điểm ảnh một trục. $P\,b$ (xanh lá) là hình chiếu của nó lên đường thẳng của mẫu, và phần dư (tím) vuông góc với đường thẳng đó.](figure:one_space)

Phần dư trực giao với $a$, nên trong nó không còn chút nào của mẫu: $a \cdot (b - P\,b) = {{ k1.check }} = 0$.

## Mẫu phải trở lại nguyên vẹn

Một mảnh ảnh đã nằm sẵn trên đường thẳng thì hình chiếu của nó là chính nó. Vậy $P\,a = a$, và chiếu hai lần cũng như chiếu một lần: $P\,P = P$.

Điều này còn giúp kiểm tra phép chia. Chỗ dễ sai là quên chia, hoặc chỉ chia cho độ dài của $a$. Nếu không chia, $(a\,a^\top)\,a = a\,(a^\top a) = {{ k1.aa }}\,a$: mẫu trở lại nhưng dài gấp ${{ k1.aa }}$ lần. Vậy phải chia cho cả $a^\top a$, tức bình phương độ dài.

## Tiếp theo

Một mẫu sinh ra một đường thẳng, hai mẫu sinh ra một mặt phẳng. Khi đó cái gì thay cho phép chia?
