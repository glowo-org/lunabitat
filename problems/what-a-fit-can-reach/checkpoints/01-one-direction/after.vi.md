## Ma trận của bạn, và phần nó để lại

Mẫu của bạn có $a^\top a = {{ k1.aa_work }} = {{ k1.aa }}$. Các tích $a_i\,a_j$ lấp đầy ma trận, và phép chia biến nó thành một phép chiếu:

$$
P = \frac{1}{ {{ k1.aa }} }{{ k1.outer | tex }}{% if k1.reduces %} = {{ k1.P | tex }}{% endif %}
$$

Với mảnh ảnh của bạn, $a^\top b = {{ k1.ab_work }} = {{ k1.ab }}$, nên mảnh ảnh chứa $g = {{ k1.g_work }}$ phần của mẫu:

$$
P\,b = {{ k1.along_name }} = {{ k1.along | tex }} \qquad b - P\,b = {{ k1.left | tex }}
$$

![Mảnh ảnh của bạn (đen) là tổng của hai phần: phần dọc theo mẫu (xanh lá) và phần dư (tím).](figure:one_split)

Hãy kiểm tra kết quả. Lấy tích vô hướng của phần dư với mẫu:

$$
a \cdot (b - P\,b) = {{ k1.check }} = 0
$$

Không còn chút nào của mẫu.

Cùng phép tách đó có thể vẽ trong không gian, với một trục cho mỗi điểm ảnh:

![Mảnh ảnh $b$ của bạn thành một mũi tên trong không gian; các trục 1, 2 và 3 là ba điểm ảnh. Mọi lượng của mẫu nằm trên đường thẳng xanh dương. $P\,b$ (xanh lá) là chân đường vuông góc hạ từ đầu mút của $b$, và phần dư (tím) gặp đường thẳng theo một góc vuông.](figure:one_space)

<!-- page -->

## Đây là loại ma trận gì

Ba điều đúng với $P$ của bạn. Chúng sẽ đúng với mọi ma trận chiếu trong bài này.

- **Nó đối xứng.** Phần tử ở hàng $i$ và cột $j$ là $a_i\,a_j$ chia cho ${{ k1.aa }}$, và $a_i\,a_j = a_j\,a_i$.
- **Làm hai lần cũng như một lần**: $P\,P = P$. $P$ thứ nhất đặt mảnh ảnh lên đường thẳng của $a$. Một mảnh ảnh trên đường thẳng đó đã hoàn toàn là mẫu, nên $P$ thứ hai không thay đổi gì.
- **Không thể đảo ngược nó.** Hãy nhìn các cột của $P$ của bạn: mỗi cột là một bội của $a$. Vì vậy hạng (rank) của $P$ là 1 và định thức (determinant) của nó bằng 0. Nhiều mảnh ảnh có cùng $P\,b$, và không ma trận nào cho bạn biết bạn đã bắt đầu từ mảnh nào trong số đó. Một phép chiếu quên đi phần mà nó bỏ đi.

Ma trận bỏ mẫu đi là $I - P$:

$$
I - P = \frac{1}{ {{ k1.aa }} }{{ k1.remover | tex }}
$$

Nó cũng là một phép chiếu: đối xứng, và làm hai lần cũng như một lần. Nó chiếu lên tất cả các mảnh ảnh không chứa chút nào của mẫu, cả một mặt phẳng các mảnh ảnh như vậy.

## Hai lỗi cần tránh

- **Phép chia.** Không có nó, $a\,a^\top$ không phải là một phép chiếu: $(a\,a^\top)\,a = a\,(a^\top a) = {{ k1.aa }}\,a$, nên chính mẫu của bạn sẽ ra dài gấp ${{ k1.aa }}$ lần. Chia cho độ dài của $a$ cũng chưa đủ. Phải chia cho bình phương độ dài, $a^\top a$. Chỉ một mẫu có độ dài 1 mới không cần chia.
- **Chép lại mẫu hằng.** Trừ trung bình bỏ đi mẫu $(1, 1, 1)$, và không bỏ mẫu nào khác. Trung bình của mảnh ảnh của bạn là ${{ k1.mean }}$, và mảnh ảnh của bạn trừ đi trung bình là $({{ k1.mean_left | join(',\\ ') }})$. Lấy tích vô hướng của nó với $a$ của bạn: ${{ k1.mean_check }} = {{ k1.mean_dot }}$, không phải 0. Mẫu của bạn sẽ vẫn còn trong mảnh ảnh.

## Tiếp theo

Một mẫu trải ra một đường thẳng. Checkpoint tiếp theo bỏ hai mẫu cùng lúc. Hai mẫu trải ra một mặt phẳng, và phép chia cho $a^\top a$ trở thành một thứ lớn hơn.
