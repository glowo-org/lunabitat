## Góc vuông quyết định tất cả

![$v$ của bạn được tách dọc theo $d$: cái bóng $p$ (tím) nằm trên đường thẳng, và phần còn lại $r$ (xanh lá) vuông góc với nó.{% if dim == 3 %} Đây là mặt phẳng chứa $v$ và $d$, đặt phẳng lên trang giấy.{% endif %}{% if short_split %} Ở đây $p$ rất ngắn: $v$ gần như vuông góc với $d$.{% endif %}](figure:projected)

Cái bóng $p$ nằm trên đường thẳng, nên nó bằng một số $c$ nhân với $d$. Chỉ riêng góc vuông đã đủ để xác định số đó: phần còn lại $v - c\,d$ phải có tích vô hướng với $d$ bằng 0.

$$
(v - c\,d) \cdot d = v \cdot d - c\,(d \cdot d) = 0 \quad\Longrightarrow\quad c = \frac{v \cdot d}{d \cdot d}
$$

$$
p = \frac{v \cdot d}{d \cdot d}\, d
$$

Với các vectơ của bạn, $v \cdot d = {{ vd }}$ và $d \cdot d = {{ dd }}$, nên

$$
p = {{ c_tex }} {{ d | tex }} = {{ proj | tex }}
$$

## $d \cdot d$, không phải $\lVert d \rVert$

Một lỗi hay gặp là chỉ chia cho độ dài $\lVert d \rVert$ một lần, trong khi $d \cdot d$ là $\lVert d \rVert^2$. Để thấy vì sao phải là bình phương, hãy kéo đầu mút của $d$ tới $({{ half_d | join(', ') }})$, ngắn đi một nửa, rồi tới $({{ minus_d | join(', ') }})$, qua phía bên kia gốc toạ độ.

![{% if dim == 2 %}$d$ (xanh dương) và $v$ (cam) của bạn{% else %}Hai vectơ của một mặt phẳng, $d$ (xanh dương) và $v$ (cam),{% endif %} để kéo, và cái bóng của $v$ trên $d$ (tím). Số chỉ độ dài của cái bóng mang dấu trừ khi cái bóng ngược hướng với $d$.](figure:drag_widget)

Cái bóng không di chuyển: nó phụ thuộc vào đường thẳng, không phụ thuộc vào mũi tên bạn chọn trên đó. Vậy một nửa của $d$ phải cho cùng một $p$ như $d$. Tử số, $(v \cdot d)\, d$, chứa $d$ hai lần nên chỉ còn một phần tư. Mẫu số cũng phải còn một phần tư: $d \cdot d$ đúng như vậy, còn $\lVert d \rVert$ chỉ giảm một nửa.

Khi $d$ có độ dài 1, phân số biến mất: $p = (v \cdot d)\, d$. Đó là lý do code thị giác máy tính luôn giữ các pháp tuyến và các hướng có độ dài 1.

## Tiếp theo

$p$ là phần của $v$ dọc theo đường thẳng. Tiếp theo là phần vuông góc với nó.
