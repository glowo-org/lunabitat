## Một con số quyết định tất cả

![$v$ của bạn được tách dọc theo $d$: cái bóng $p$ (tím) nằm trên đường thẳng, và phần còn lại $r$ (xanh lá) vuông góc với đường thẳng.{% if dim == 3 %} Ở đây không vẽ không gian: $v$ và $d$ nằm trong một mặt phẳng đi qua gốc toạ độ, và đây là mặt phẳng đó, đặt phẳng lên trang giấy.{% endif %}{% if short_split %} Ở đây $p$ rất ngắn: $v$ gần như vuông góc với $d$.{% endif %}](figure:projected)

Hãy nhìn $p$: nó nằm trên đường thẳng, nên nó bằng một số $c$ nhân với $d$. Con số đó là tất cả những gì bạn cần tìm, và góc vuông cho ra nó. Phần còn lại $v - c\,d$ phải có tích vô hướng (dot product) bằng 0 với $d$:

$$
(v - c\,d) \cdot d = 0 \quad\Longrightarrow\quad c = \frac{v \cdot d}{d \cdot d}, \qquad p = \frac{v \cdot d}{d \cdot d}\, d
$$

Với các vectơ của bạn, $v \cdot d = {{ vd }}$ và $d \cdot d = {{ dd }}$, nên $c = {{ c_tex }}$ và

$$
p = {{ c_tex }} {{ d | tex }} = {{ proj | tex }}
$$

## $d \cdot d$, không phải $\lVert d \rVert$

Mẫu số của phân số là $d \cdot d = \lVert d \rVert^2$. Một lỗi hay gặp là chỉ chia cho $\lVert d \rVert$. Để thấy vì sao cần cả hai, hãy viết $u = d / \lVert d \rVert$, mũi tên dài 1 dọc theo $d$. Khi đó

$$
p = (v \cdot u)\, u
$$

- Số $v \cdot u = \frac{v \cdot d}{\lVert d \rVert}$ là độ dài của cái bóng. Nó âm khi góc giữa $v$ và $d$ lớn hơn $90^\circ$. Nó được gọi là **thành phần vô hướng** (scalar component) của $v$ dọc theo $d$; của bạn là ${{ comp_tex }}$.
- Chữ $u$ thứ hai tạo ra một mũi tên có độ dài đó, nằm dọc đường thẳng.

Mỗi $u$ đưa một $\lVert d \rVert$ xuống mẫu số. Với một hướng có độ dài 1, phân số biến mất. Đó là lý do code thị giác máy tính luôn giữ các pháp tuyến và các hướng có độ dài 1.

## Chỉ đường thẳng là quan trọng

Thay $d$ bằng $2d$ hoặc $-d$. Tử số và mẫu số của phân số thay đổi cùng một hệ số, nên $p$ vẫn ở nguyên chỗ cũ. Cái bóng phụ thuộc vào đường thẳng, không phụ thuộc vào mũi tên bạn chọn trên nó.

Hãy thử bên dưới. Widget bắt đầu với {% if dim == 2 %}$d$ và $v$ của bạn{% else %}hai vectơ của một mặt phẳng, vì các vectơ của bạn nằm trong không gian{% endif %}. Kéo đầu mút của $d$ dọc theo đường thẳng của nó, kể cả qua khỏi gốc toạ độ: cái bóng màu tím không di chuyển. Bây giờ kéo $d$ lệch khỏi đường thẳng: cái bóng di chuyển. Con số dưới widget là thành phần vô hướng, tức độ dài của cái bóng kèm theo dấu.

![$d$ (xanh dương) và $v$ (cam) để kéo, và cái bóng của $v$ trên $d$ (tím).](figure:drag_widget)

## Không phải chiều ngược lại

![Với số liệu riêng, $v = (1, 4)$ và $d = (4, 1)$: bóng của $v$ trên $d$ (tím), và bóng của $d$ trên $v$ (đỏ). Hai mũi tên khác nhau, trên hai đường thẳng khác nhau.](figure:swapped)

Hai vectơ không đóng cùng một vai trò. Hãy nhìn mũi tên màu đỏ: đó là bóng của $d$ trên $v$. Nó nằm trên đường thẳng dọc theo $v$, nên không thể là $p$.

## Trong thị giác máy tính

Thành phần vô hướng đã là một công thức của thị giác máy tính. Lấy một bề mặt mờ có pháp tuyến đơn vị (unit normal) $n$, được chiếu sáng từ hướng đơn vị $l$. Độ sáng của nó tỉ lệ với $n \cdot l$ (định luật Lambert): độ dài của bóng của $l$ trên pháp tuyến.

## Tiếp theo

$p$ là phần của $v$ dọc theo đường thẳng. Tiếp theo là phần vuông góc với nó.
