## Phép chiếu của bạn

Các mẫu của bạn cho

$$
A^\top A = {{ k2.N | tex }} \qquad (A^\top A)^{-1} = \frac{1}{ {{ k2.det }} }{{ k2.adj | tex }}
$$

Nhân $A$, ma trận số nguyên và $A^\top$, rồi chia cho ${{ k2.det }}$ ở cuối:

$$
P = \frac{1}{ {{ k2.det }} }{{ k2.raw | tex }}{% if k2.det != k2.P_den %} = \frac{1}{ {{ k2.P_den }} }{{ k2.P_num | tex }}{% endif %}
$$

Mảnh ảnh của bạn tách thành

$$
p = P\,b = {{ k2.p | tex }} \qquad e = b - p = {{ k2.e | tex }}
$$

![Mảnh ảnh $b$ của bạn, mảnh ảnh khớp $p$ (xanh lá) trong mặt phẳng của các mẫu, và phần dư $e$ (tím) đi từ $p$ đến $b$. Phần dư rời mặt phẳng theo một góc vuông.](figure:two_foot)

Phần dư trực giao với cả hai mẫu:

$$
a_1 \cdot e = {{ k2.check1 }} = 0 \qquad a_2 \cdot e = {{ k2.check2 }} = 0
$$

Vậy $p$ là tổ hợp của hai mẫu gần $b$ nhất, và $e$ không chứa chút nào của mẫu nào.

Hãy để ý những gì đã đi vào $P$: hai mẫu của bạn, và không có mảnh ảnh nào. Mảnh ảnh tiếp theo được chiếu bằng chính chín số đó.

## Một cách ngắn hơn, chỉ trong ba chiều

Mặt phẳng của bạn có một pháp tuyến (normal), và bài *Normals, Areas and Lines Through Points* đã cho nó dưới dạng một tích có hướng (cross product):

$$
a_1 \times a_2 = {{ k2.cross | tex }}{% if k2.cross_factor != 1 %} = {{ k2.cross_scale }}{{ k2.n | tex }}{% endif %}
$$

Lấy $n = ({{ k2.n | join(',\\ ') }})$. Phần dư là phần của $b$ dọc theo $n$, và một phép chiếu lên một hướng là ma trận của checkpoint 1. Bỏ phần đó đi, và bạn ở trong mặt phẳng:

$$
P = I - \frac{n\,n^\top}{n^\top n} = I - \frac{1}{ {{ k2.nn }} }{{ k2.n_outer | tex }}
$$

Đây cũng là ma trận ở trên. Phần dư của bạn là $e = {{ k2.share }}$.

Cách ngắn này dùng được vì ba điểm ảnh bớt đi hai mẫu thì còn lại một hướng. Một mảnh ảnh thật có hàng trăm điểm ảnh. Bỏ đi hai mẫu, và còn lại hàng trăm hướng. Không tích có hướng nào cho ra chúng, nhưng công thức $A\,(A^\top A)^{-1} A^\top$ vẫn dùng được.

<!-- page -->

## Sao không chiếu lên từng cột một?

Bạn đã biết chiếu lên một cột. Vậy sao không chiếu lên $a_1$, chiếu lên $a_2$, rồi cộng hai kết quả lại?

Với mảnh ảnh của bạn, cách đó cho $({{ k2.separate | join(',\\ ') }})$, không phải $p = ({{ k2.p | join(',\\ ') }})$ của bạn. Hình dưới đây cho thấy chỗ sai, trong mặt phẳng.

![Trái: hai hướng không vuông góc với nhau. Hình chiếu của $v$ lên chúng (xanh dương, cam), cộng lại, cho mũi tên đỏ, không phải $v$. Phải: hai hướng vuông góc. Giờ hai hình chiếu cộng lại đúng bằng $v$.](figure:separate_fails)

Hai mẫu của bạn không trực giao: $a_1 \cdot a_2 = {{ k2.a1a2 }}$. Mỗi mẫu chứa một phần của mẫu kia. Chiếu lên từng mẫu, và phần chung của chúng bị tính hai lần.

Hãy nhìn lại $A^\top A$. Số ${{ k2.a1a2 }}$ nằm ngoài đường chéo của nó, hai lần. Thừa số $(A^\top A)^{-1}$ ở giữa $P$ là thứ sửa lại điều đó. Nếu hai cột trực giao, $A^\top A$ sẽ là ma trận chéo, nghịch đảo của nó sẽ là hai phép chia, và công thức sẽ tách thành hai phép chiếu kiểu checkpoint 1, cộng lại.

Vậy các cột trực giao làm cho một phép khớp trở nên đơn giản. Checkpoint tiếp theo làm cho các cột trực giao.

## Ví dụ bỏ đi những gì

Quay lại ví dụ trong đề, độ sáng không đổi và dốc. Pháp tuyến của nó là $n = (1, -2, 1)$, nên

$$
I - P = \frac{1}{6}\begin{bmatrix} 1 & -2 & 1 \\ -2 & 4 & -2 \\ 1 & -2 & 1 \end{bmatrix}
$$

Bỏ một độ sáng không đổi và một dốc đều khỏi ba điểm ảnh, và thứ còn lại là lượng của mẫu $(1, -2, 1)$: số $b_1 - 2\,b_2 + b_3$. Thị giác máy tính biết rõ mẫu này. Đó là sai phân bậc hai (second difference). Lấy nó dọc theo một hàng và dọc theo một cột, cộng hai kết quả lại, và bạn có kernel Laplacian mà bài *Blur Detection by Laplacian Variance* chạy trên cả bức ảnh. Giờ bạn thấy vì sao kernel đó được dùng: nó không thấy một độ sáng chung, và không thấy một vùng sáng tối thay đổi đều. Cả hai đều bị chiếu bỏ đi.
