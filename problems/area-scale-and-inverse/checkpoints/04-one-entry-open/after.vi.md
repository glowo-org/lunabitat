{%- set sh = open.show -%}
## Một đường thẳng theo $k$

![$H$ của bạn. Hàng {{ sh.k_row }} chứa $k$ (xanh lá); hàng {{ sh.other_rows[0] }} và hàng {{ sh.other_rows[1] }} (xanh dương và cam) không chứa $k$.](figure:your_h)

Chỉ hàng {{ sh.k_row }} của $H$ chứa $k$. Mặt nào của hình hộp cũng có thể làm đáy, nên hãy lấy hai hàng còn lại làm đáy: hàng {{ sh.other_rows[0] }} và hàng {{ sh.other_rows[1] }}. Tích có hướng của chúng không chứa $k$:

$$
r_{{ sh.other_rows[0] }} \times r_{{ sh.other_rows[1] }} = {{ sh.row_b | tex }} \times {{ sh.row_c | tex }} = {{ sh.lost | tex }}
$$

Tích vô hướng của hàng {{ sh.k_row }} với nó chính là định thức:

$$
\det H = {{ sh.dot_work }} = {{ sh.line }}
$$

Với $k = {{ open.k0 }}$, giá trị đó là ${{ sh.line_at_k0 }} = {{ sh.det0 }}$, và nó bằng 0 khi $k = {{ sh.ks }}$.

Khi $k$ thay đổi, định thức thay đổi theo một đường thẳng. Nó buộc phải vậy: $k$ nằm trong một hàng, và hàng đó gặp phần còn lại của ma trận qua đúng một tích vô hướng, với một vectơ không chứa $k$. Mọi phần tử của mọi ma trận đều tác động lên định thức theo cách này.

## Dẹt

Với $k = {{ sh.ks }}$, ma trận là

$$
H = {{ sh.Hs | tex }}
$$

và hàng {{ sh.k_row }} nằm trong mặt phẳng của hai hàng kia. Hình hộp dựng trên ba hàng có đáy mà không có chiều cao.

![Hàng {{ sh.other_rows[0] }} và hàng {{ sh.other_rows[1] }} của $H$ (xanh dương, cam) căng thành một mặt phẳng (xám). Hàng {{ sh.k_row }} với $k = {{ open.k0 }}$ (xám, nét đứt) nhô ra khỏi mặt phẳng đó. Với $k = {{ sh.ks }}$ (xanh lá), nó nằm trong mặt phẳng. Tích có hướng $n$ (tím, không theo tỉ lệ) vuông góc với mặt phẳng.](figure:rows_fall_flat)

## Vectơ bị mất

Gọi tích có hướng ở trên là $n = ({{ sh.lost | join(", ") }})$. Nó vuông góc với hàng {{ sh.other_rows[0] }} và hàng {{ sh.other_rows[1] }}, như mọi tích có hướng vuông góc với hai thừa số của nó. Tích vô hướng của nó với hàng {{ sh.k_row }} là định thức, giờ bằng 0, nên nó cũng vuông góc với hàng đó. Một vectơ vuông góc với cả ba hàng chính là thứ mà $Hv = 0$ đòi hỏi:

$$
{{ sh.Hs | tex }} {{ sh.lost | tex }} = \begin{bmatrix} 0 \\ 0 \\ 0 \end{bmatrix}
$$

{% if not sh.lost_is_v %}Nó là một bội của $({{ sh.v | join(", ") }})$, nên có cùng phương. {% endif %}Bạn đã có vectơ này trên giấy trước khi biết giá trị của $k$. Hai hàng không chứa $k$ quyết định phương nào bị mất. $k$ chỉ quyết định hàng của nó có nằm trong mặt phẳng của hai hàng kia hay không. Lấy tích có hướng của hai hàng bất kỳ của ma trận suy biến, bạn đều được một bội của cùng vectơ đó.

Có hai chỗ dễ sai ở đây.

- **Hàng của $k$ với giá trị cũ.** Lấy tích có hướng của hàng {{ sh.k_row }} như hiện giờ, với $k = {{ open.k0 }}$, và một hàng khác. Kết quả vuông góc với một hàng mà ma trận suy biến không có.
- **Cột thay vì hàng.** Tích có hướng của hai cột đầu của ma trận suy biến là $u = ({{ sh.u | join(", ") }})$, và $Hu = ({{ sh.Hu | join(", ") }})$, khác không. $u$ vuông góc với các cột, nên chính ma trận chuyển vị của $H$ mới đưa nó về không. $Hv$ được tạo từ các tích vô hướng với các hàng.

## Không có đường quay về

$H$ đưa $v$ về không, và nó cũng đưa vectơ không về không. Vậy là đã có hai vectơ có cùng một ảnh. Còn nhiều hơn thế: với mọi vectơ $x$,

$$
H(x + v) = Hx + Hv = Hx
$$

nên $x$ và $x + v$ rơi vào cùng một chỗ, và $x$ cộng với bất kỳ bội nào của $v$ cũng vậy. Một ánh xạ quay về sẽ phải đưa chỗ đó tới tất cả các điểm này cùng lúc. Đó là ý nghĩa của định thức bằng 0. Công thức của ma trận nghịch đảo thất bại vì không có gì để chia, và đằng sau công thức, chính ánh xạ đã vứt bỏ một phương.

Một ma trận vứt bỏ bao nhiêu, và điều đó ảnh hưởng thế nào tới nghiệm của một hệ phương trình, là chủ đề của một bài khác trong khối này.

<!-- page -->

## Gần suy biến

Ước lượng của bạn có $k = {{ open.k0 }}$ và định thức ${{ sh.det0 }}$. Nó cách giá trị làm ma trận sụp đổ ${{ sh.gap }}$ đơn vị.

Với một ma trận tác động lên các pixel viết dưới dạng $(x, y, 1)$, sự sụp đổ có một ý nghĩa rõ ràng. Mọi bội của một vectơ như vậy đều biểu diễn cùng một pixel, còn $(0, 0, 0)$ không biểu diễn pixel nào. Nên điểm $v$ hoàn toàn không có ảnh qua $H$ suy biến, và ảnh của mọi điểm khác rơi trên một đường thẳng duy nhất của bức ảnh thứ hai: cả bức ảnh bị ép thành một đường thẳng.

Một ước lượng không cần chạm tới giá trị đó mới thành vô dụng. Ở gần nó, bức ảnh bị ép gần như thành một đường thẳng. Đường quay về, thứ vòng lặp biến dạng cần, chia cho một số gần bằng không, nên các phần tử của nó rất lớn, và một sai số nhỏ ở một cặp điểm ghép thành sai số lớn ở kết quả. Một phép biến đổi xạ ảnh (homography) hay một ánh xạ affine ra như thế khi các cặp điểm ghép đằng sau nó tệ: ghép sai cặp, hoặc các điểm gần như thẳng hàng. Vì vậy một định thức gần bằng không, so với độ lớn của các phần tử, là dấu hiệu của một ước lượng tệ, và code ước lượng các ánh xạ như vậy kiểm tra điều này rồi bỏ ước lượng đó đi.

"So với độ lớn của các phần tử" là điều quan trọng. Nhân cả một ma trận ba hàng với $c$, và định thức của nó được nhân với $c^3$: mỗi cạnh của hình hộp một hệ số, như ở checkpoint 2 là $c^2$. Và một phép biến đổi xạ ảnh chỉ được biết sai khác một hệ số: $H$ và $cH$ là cùng một ánh xạ, vậy mà định thức của chúng chênh nhau $c^3$ lần. Một khối sau có cách đo độ gần không phụ thuộc vào tỉ lệ đó.

## Các phần tử trụ, thêm một lần nữa

Checkpoint 1 đã thấy tích của các phần tử trụ là định thức, với hai hàng. Với ba hàng lập luận cũng vậy. Một bước khử trượt một cạnh của hình hộp dựng trên các hàng dọc theo một cạnh khác. Đó là một phép trượt, và thể tích giữ nguyên. Với một ma trận tam giác, hình hộp dựng trên các hàng có thể tích bằng tích các phần tử trên đường chéo.

Vậy tích của ba phần tử trụ trong *Three Matches, One Affine Map* chính là định thức của ma trận $M$ của bài đó, có các hàng là ba điểm viết dưới dạng $(x_i, y_i, 1)$. Tích hỗn tạp cho biết con số đó là gì. Theo *Normals, Areas and Lines Through Points*, $r_1 \times r_2$ là đường thẳng đi qua hai điểm đầu, và tích vô hướng của nó với điểm thứ ba bằng không đúng khi điểm thứ ba nằm trên đường thẳng đó. Tổng quát, $\det M$ bằng hai lần diện tích có dấu của tam giác tạo bởi ba điểm. "Phần tử trụ thứ ba bằng không khi ba điểm thẳng hàng" là một phát biểu về định thức.

`np.linalg.det` làm đúng như vậy. Nó khử, nhân các phần tử trụ, và đổi dấu một lần cho mỗi lần đổi chỗ hai hàng. Với ba hàng, tích hỗn tạp tính tay nhanh hơn. Với một trăm hàng, không cách nào khác đủ nhanh.

## Thị giác máy tính đọc được gì từ một định thức

- **Độ lớn nhỏ hơn 1**: phép biến dạng thu nhỏ, nhiều pixel của ảnh nguồn đứng sau một pixel của ảnh ra, và ảnh nguồn cần được làm mờ trước.
- **Dấu âm**: ánh xạ lật hình. Một "phép quay" có định thức $-1$ không phải phép quay.
- **Bằng không, hoặc gần bằng không**: không có đường quay về, hoặc không có đường nào đáng tin. Ước lượng là tệ.
- **Mọi trường hợp khác**: có đường quay về. Với một phép biến dạng có phép dời, đó là $A^{-1}$ với $-A^{-1} t$ bên cạnh, ánh xạ mà vòng lặp qua các pixel ra dùng tới.

## Một dòng cần nhớ

$$
\det A = \text{hệ số nhân vào mọi diện tích, kèm dấu}
$$

Âm nghĩa là bị lật. Bằng không nghĩa là không có đường quay về.
