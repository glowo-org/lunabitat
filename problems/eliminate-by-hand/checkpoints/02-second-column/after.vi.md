## Một phương trình chỉ còn một ẩn

![Toàn bộ phép khử. Mỗi bước dùng phần tử trụ xanh dương để khử các phần tử màu cam. $U$ có các số 0 bên dưới đường chéo và ba phần tử trụ trên đường chéo.](figure:whole_elimination)

Hãy đọc các hàng của $U$ như những phương trình cho hàng thứ nhất của ánh xạ. Vế phải thì chưa có:

$$
\begin{aligned} {{ show.U_rows[0] }} &= \dots \\ {{ show.U_rows[1] }} &= \dots \\ {{ show.U_rows[2] }} &= \dots \end{aligned}
$$

Phương trình cuối chỉ chứa một ẩn. Ta khử chính là để có được điều này.

Các phần tử trụ (pivot) của bạn là ${{ show.pivots[0] }}$, ${{ show.pivots[1] }}$ và ${{ show.pivots[2] }}$. Chỉ phần tử đầu tiên đọc được từ $M$: ở chỗ của phần tử thứ hai, $M$ có ${{ show.y2 }}$, và bước đầu đã làm nó đổi. Vì vậy ${\ell_{32} = {{ show.l32 }}}$ cũng được tính từ những phần tử đã đổi. Tích của ba phần tử trụ, ở đây là ${{ show.pivot_product }}$, là một con số mà một bài sau sẽ giải thích, *Undoing a Warp*.

## Khi phần tử trụ cuối bằng 0

Phần tử trụ cuối bằng 0 khi và chỉ khi ba điểm nằm trên một đường thẳng. Khi đó điểm thứ ba không cho thêm thông tin gì: hàng của nó trong $M$ là một tổ hợp của hai hàng kia, và phép khử biến cả hàng thành 0. Phương trình cuối không còn ẩn nào, nên ba cặp điểm ghép thẳng hàng không xác định được một ánh xạ affine (affine map).

![Trái: ba điểm của bạn, không thẳng hàng. Giữa: ba điểm trên một đường thẳng. Phải: $U$ của chúng, với hàng cuối toàn số 0 (đỏ).](figure:on_a_line)

## Tiếp theo

$U$ mới chỉ là vế trái của một hệ phương trình. Các vế phải thì vẫn chưa đổi gì.
