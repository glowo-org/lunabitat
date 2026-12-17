## Tam giác trên

![Toàn bộ phép khử: $M$, rồi $M_1$, rồi $U$. Mỗi bước khử các phần tử màu cam bằng phần tử trụ xanh dương. $U$ kết thúc với các số không bên dưới đường chéo và ba phần tử trụ nằm trên đường chéo.](figure:whole_elimination)

$$
U = {{ show.U | tex }} \qquad \ell_{32} = {{ show.l32 }}
$$

Các phần tử trụ (pivot) của bạn là ${{ show.pivots[0] }}$, ${{ show.pivots[1] }}$ và ${{ show.pivots[2] }}$. Giờ hãy đọc các hàng của $U$ như các phương trình cho hàng thứ nhất của ánh xạ. Vế phải thì chưa tới:

$$
\begin{aligned} {{ show.U_rows[0] }} &= \dots \\ {{ show.U_rows[1] }} &= \dots \\ {{ show.U_rows[2] }} &= \dots \end{aligned}
$$

Hãy nhìn phương trình cuối: nó chỉ chứa một ẩn. Phép khử làm ra chính là để có điều đó.

## Phần tử trụ đến từ ma trận đã đổi

Phần tử trụ thứ hai của bạn là ${{ show.pivots[1] }}$: phần tử mà bước đầu để lại ở hàng 2. Trong $M$, chỗ đó là ${{ show.y2 }}$. Chỉ phần tử trụ đầu tiên là đọc được từ $M$ như đề cho. Mọi phần tử trụ sau đều đã bị các bước trước làm đổi, và $\ell_{32}$ cũng được tạo từ các phần tử đã đổi.

Bước thứ hai cũng làm đổi cả hàng 3: phần tử cuối của nó đi từ ${{ show.last_before }}$ thành ${{ show.pivots[2] }}$, phần tử trụ thứ ba.

## Không hàng nào bị co giãn

Chia mỗi hàng của $U$ cho phần tử trụ của nó, bạn được

$$
{{ show.scaled | tex }}
$$

Đây cũng là vế trái của một hệ đúng, và vài sách giáo khoa làm thêm cả bước cuối này. Nhưng các phần tử trụ đã biến mất khỏi nó. Các bước tiếp theo cần $U$ đúng như nó đang là. Và tích của ba phần tử trụ, ở đây là ${{ show.pivot_product }}$, là một con số mà một bài sau trong nhóm này sẽ giải thích ý nghĩa.

## Phần tử trụ thứ ba và ba điểm của bạn

Nếu ba điểm của bạn nằm trên một đường thẳng, phần tử trụ thứ ba sẽ ra bằng không, và phương trình cuối mất ẩn duy nhất của nó: ba cặp điểm ghép trên một đường thẳng không xác định được một ánh xạ affine. Các điểm của bạn không thẳng hàng, phần tử trụ thứ ba của bạn là ${{ show.pivots[2] }}$, và phép khử đi đến cùng.

![Trái: ba điểm của bạn, không thẳng hàng; phần tử trụ thứ ba của bạn là ${{ show.pivots[2] }}$. Giữa: ba điểm trên một đường thẳng. Phải: $U$ của chúng, qua cùng các bước. Cả hàng cuối của nó bằng không, nên phương trình cuối không còn ẩn nào.](figure:on_a_line)

## Tiếp theo

$U$ mới chỉ là vế trái của một hệ. Vế phải thì vẫn chưa đổi.
