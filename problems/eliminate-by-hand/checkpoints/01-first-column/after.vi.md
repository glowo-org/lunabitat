## Hai số không và một hệ nhỏ hơn

![Bước đầu của bạn. Trái: $M$, với phần tử trụ (xanh dương) và các phần tử cần khử (cam). Phải: $M_1$. Bên dưới phần tử trụ giờ có hai số không, và góc màu tím là phần còn lại phải giải.](figure:first_step)

$$
M_1 = {{ show.M1 | tex }} \qquad \ell_{21} = {{ show.l21 }} \qquad \ell_{31} = {{ show.l31 }}
$$

Hãy nhìn $M_1$. Hàng thứ nhất không đổi. Bên dưới nó, cột thứ nhất bằng không: phương trình thứ hai và thứ ba không còn chứa $a$ (hay $d$, ở hệ kia).

Phần còn lại của hàng 2 và hàng 3 là góc màu tím,

$$
{{ show.block | tex }}
$$

và đó là một hệ hai phương trình với hai ẩn còn lại. Một bước đã biến bài toán ba ẩn thành bài toán hai ẩn.

## Bước khử làm gì với một hàng

Lấy hàng 2. Hệ số nhân (multiplier) của nó là $\ell_{21} = {{ show.l21_work }} = {{ show.l21 }}$, và bước khử là

$$
{{ show.row2_work }}
$$

Ở đây có ba chỗ dễ sai.

- **Cả hàng đều đổi.** Bước này có mục đích đặt một số không vào cột 1, nhưng nó cũng làm đổi hai phần tử còn lại của hàng. Nếu bạn viết số không rồi chép phần còn lại của hàng từ $M$, hàng đó không còn là một phương trình mà ánh xạ của bạn thoả mãn.
- **Hệ số nhân là thứ bạn trừ đi.** {% if show.negative %}${{ show.negative.name }} = {{ show.negative.value }}$ của bạn là số âm. Trừ ${{ show.negative.value }}$ lần một hàng cũng là cộng ${{ show.negative.size }}$ lần hàng đó, nhưng hệ số nhân vẫn là ${{ show.negative.value }}$, không phải ${{ show.negative.size }}$.{% else %}Cả hai hệ số của bạn đều dương. Khi phần tử cần khử và phần tử trụ (pivot) trái dấu, hệ số nhân là số âm, và trừ một bội âm của một hàng cũng là cộng. Dù vậy, hệ số nhân vẫn giữ dấu trừ của nó.{% endif %} Bạn sẽ dùng lại các hệ số nhân về sau, kể cả dấu.
- **Số nào nằm trên.** Hệ số nhân là phần tử cần khử chia cho phần tử trụ: phần tử cần khử ở trên, phần tử trụ ở dưới. Nếu lật ngược phân số, phép trừ không để lại số không.

## Tiếp theo

Cột thứ nhất đã xong, và hàng thứ nhất cũng vậy. Trong góc màu tím, còn một phần tử phải khử.
