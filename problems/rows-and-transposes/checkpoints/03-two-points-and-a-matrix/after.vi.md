## Ma trận đổi bên

Trong $x'^\top F x$ bạn đặt dấu ngoặc kiểu nào cũng được. Bạn đã tính $s$ thành $x'^\top (Fx)$, hoặc theo một thứ tự khác cho cùng con số. Giờ hãy đặt ngoặc theo kiểu kia:

$$
x'^\top F x = (x'^\top F)\,x
$$

$x'^\top F$ là một hàng. Một hàng nhân $x$ là một tích vô hướng với $x$. Để viết nó thành tích vô hướng, hãy dựng hàng đó đứng lên thành một cột: đó là cột nào? Quy tắc của checkpoint 2 cho bạn câu trả lời: $(F^\top x')^\top = x'^\top F$, vì chuyển vị của $F^\top$ lại là $F$. Vậy hàng đó là $l^\top$, với

$$
l = F^\top x' = {{ Ft | tex }} {{ x2 | tex }} = {{ line1 | tex }}
$$

và $x'^\top F y = l \cdot y$ với mọi $y$. Đặt chính $x$ của bạn vào chỗ $y$, và bạn phải được lại $s$. Đúng là vậy:

$$
l \cdot x = {{ s_by_line1 }} = {{ s }}
$$

Đọc theo toạ độ thuần nhất, $l$ là một đường thẳng, giống $F x$. Nó là một đường thẳng của ảnh **thứ nhất**: đường thẳng mà $x'$ cho ở đó, cũng như $F x$ là đường thẳng mà $x$ cho trong ảnh thứ hai.

![Ảnh thứ nhất: đường thẳng $l = F^\top x'$ (xanh lục) và điểm $x$ của bạn, không nằm trên nó, vì $l \cdot x = s$ khác 0.{% if slip_is_line %} Đỏ, nét đứt: đường thẳng $F x'$ của lỗi bên dưới.{% endif %} Ảnh thứ hai: đường thẳng $F x$ và điểm $x'$ của bạn.{% if near_after %} Chỗ nào một điểm trông như nằm trên một đường thẳng, thật ra nó lệch khỏi đường đó một chút.{% endif %}](figure:both_lines)

Lỗi là chuyển $F$ sang điểm kia mà không chuyển vị nó: $F x' = {{ slip | tex }}$. Nhân vô hướng với $x$ của bạn, vectơ đó cho

$$
{{ t_by_slip }} = {{ t }}
$$

chứ không phải ${{ s }}$. Đó là $x^\top F x'$: số của hai điểm khi đổi chỗ cho nhau.{% if not slip_is_line %} Ở đây $F x'$ thậm chí không phải là một đường thẳng của ảnh: hai phần tử đầu của nó bằng 0.{% endif %}{% if t_zero %} Ở đây đường thẳng sai còn đi qua đúng điểm $x$ của bạn, như thể hai điểm khớp nhau. Thật ra chúng không khớp: $s$ khác 0.{% endif %}

Nếu bạn giữ $x$ và để $x'$ thay đổi, bạn có cách đọc kia của cùng con số, và cách này không cần chuyển vị: $x'^\top F x = x' \cdot l'$ với $l' = F x = {{ line2 | tex }}$.

## Quy tắc đằng sau

Không có gì ở đây cần đến ba phần tử, hay điểm của một bức ảnh. Với mọi ma trận $A$, và các vectơ $x$ và $y$ có kích thước phù hợp,

$$
(Ax) \cdot y = x \cdot (A^\top y)
$$

vì cả hai vế đều là số $x^\top A^\top y$. Ở vế trái, $(Ax)^\top = x^\top A^\top$ theo quy tắc của checkpoint 2.

**Một ma trận chuyển từ bên này sang bên kia của một tích vô hướng bằng cách được chuyển vị.** Đây là cách nghĩ hữu ích nhất về $A^\top$: nó làm ở phía xa của tích vô hướng điều mà $A$ làm ở phía gần.

Một ma trận bằng chuyển vị của chính nó được gọi là **đối xứng (symmetric)**. Nó đổi bên được mà không cần chuyển vị. $F$ của bạn không đối xứng, và vì thế nó đứng ở đâu mới quan trọng.

<!-- page -->

## Thị giác máy tính làm gì với số này

Một điểm $x$ của ảnh thứ nhất và một điểm $x'$ của ảnh thứ hai **khớp nhau (match)** khi chúng là hình của cùng một điểm trong cảnh. Mọi cặp khớp đều thoả

$$
x'^\top F x = 0
$$

Đây là **ràng buộc epipolar (epipolar constraint)**, và đó chính là số của checkpoint này, với yêu cầu phải bằng 0. Các đường thẳng $F x$ và $F^\top x'$ được gọi là **đường epipolar (epipolar line)**.

Hãy đọc nó theo cả hai chiều:

- Giữ $x$: điểm khớp $x'$ nằm trên đường thẳng $F x$ của ảnh thứ hai.
- Giữ $x'$: điểm khớp $x$ nằm trên đường thẳng $F^\top x'$ của ảnh thứ nhất.

Một ma trận phục vụ cả hai ảnh, và phép chuyển vị phân biệt chúng. Code nào muốn lấy đường thẳng của $x'$ trong ảnh thứ nhất mà lại tính $F x'$ thay cho $F^\top x'$ thì mắc lỗi của checkpoint này. Bạn thấy lỗi đó qua những đường thẳng thường đi xa hẳn các điểm khớp.

$F$ từ đâu ra là chuyện của hình học epipolar, không phải của bài này. *Fundamental Matrix from Point Matches* ước lượng nó chỉ từ các cặp điểm khớp.

## Tiếp theo

Còn lại một tích: một ma trận với chính chuyển vị của nó.
