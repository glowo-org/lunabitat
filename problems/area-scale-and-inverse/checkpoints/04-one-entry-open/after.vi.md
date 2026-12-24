{%- set sh = open.show -%}
## Một hàng nằm trong mặt phẳng của hai hàng kia

Chỉ hàng {{ sh.k_row }} của $H$ chứa $k$. Mặt nào của hình hộp cũng có thể làm đáy, nên hãy lấy hai hàng còn lại làm đáy. Tích có hướng của chúng không chứa $k$:

$$
n = r_{{ sh.other_rows[0] }} \times r_{{ sh.other_rows[1] }} = {{ sh.row_b | tex }} \times {{ sh.row_c | tex }} = {{ sh.lost | tex }}
$$

Tích vô hướng của hàng {{ sh.k_row }} với $n$ chính là định thức:

$$
\det H = {{ sh.dot_work }} = {{ sh.line }}
$$

Với $k = {{ open.k0 }}$, nó bằng ${{ sh.line_at_k0 }} = {{ sh.det0 }}$, và nó bằng 0 khi $k = {{ sh.ks }}$. Khi đó hàng {{ sh.k_row }} nằm trong mặt phẳng của hai hàng kia, và hình hộp không còn chiều cao.

![Hàng {{ sh.other_rows[0] }} và hàng {{ sh.other_rows[1] }} tạo thành một mặt phẳng (xám). Hàng {{ sh.k_row }} nằm ngoài mặt phẳng đó khi $k = {{ open.k0 }}$ (nét đứt), và nằm trong nó khi $k = {{ sh.ks }}$ (xanh lá). Tích có hướng $n$ (tím, không theo tỉ lệ) vuông góc với mặt phẳng.](figure:rows_fall_flat)

## Vectơ bị mất

$n$ vuông góc với hai thừa số của nó, là hàng {{ sh.other_rows[0] }} và hàng {{ sh.other_rows[1] }}. Tích vô hướng của nó với hàng {{ sh.k_row }} là định thức, giờ bằng 0, nên nó cũng vuông góc với hàng đó. Đó chính là điều mà $Hv = 0$ đòi hỏi:

$$
{{ sh.Hs | tex }} {{ sh.lost | tex }} = \begin{bmatrix} 0 \\ 0 \\ 0 \end{bmatrix}
$$

Vậy $v = n$ là một đáp án{% if not sh.lost_is_v %}, và bội $({{ sh.v | join(", ") }})$ của nó cũng vậy{% endif %}. Hãy lấy tích có hướng của các hàng, đừng lấy của các cột: tích có hướng của hai cột đầu là $u = ({{ sh.u | join(", ") }})$, và $Hu = ({{ sh.Hu | join(", ") }})$ khác vectơ không.

## Không có đường quay về

Với mọi vectơ $x$,

$$
H(x + v) = Hx + Hv = Hx
$$

nên $x$ và $x + v$ rơi vào cùng một chỗ, và không ánh xạ nào từ chỗ đó đưa về được cả hai. Đó là ý nghĩa của định thức bằng 0. Một ma trận như vậy làm mất bao nhiêu, và điều đó ảnh hưởng thế nào tới một hệ phương trình, là chủ đề của *None, One or a Line of Them*.

Một ma trận ước lượng được không cần suy biến hẳn mới thành vô dụng. Khi định thức của nó gần bằng 0 so với độ lớn của các phần tử, đường quay về phải chia cho một số rất nhỏ, và một sai số nhỏ ở một cặp điểm khớp thành một sai số lớn. Code ước lượng những ma trận này loại bỏ các kết quả như vậy.

## Tích của các phần tử trụ

*Three Matches, One Affine Map* để lại một con số chưa rõ ý nghĩa: tích của các phần tử trụ (pivot). Nó chính là định thức. Một bước khử lấy một hàng trừ đi một bội của hàng khác. Việc đó trượt một cạnh của hình hộp dọc theo một cạnh khác, tức một phép trượt (shear), nên thể tích giữ nguyên. Cuối cùng ma trận có dạng tam giác, và định thức của nó là tích các phần tử trên đường chéo:

$$
\det = \text{tích của các phần tử trụ, đổi dấu một lần cho mỗi lần đổi chỗ hai hàng}
$$

Các hàng của ma trận trong bài đó là ba điểm, viết dưới dạng $(x_i, y_i, 1)$. $r_1 \times r_2$ là đường thẳng đi qua hai điểm đầu (*Normals, Areas and Lines Through Points*), và tích vô hướng của nó với điểm thứ ba bằng 0 đúng khi điểm thứ ba nằm trên đường thẳng đó. Vậy ma trận suy biến đúng khi ba điểm thẳng hàng.

Chỉ một con số đã cho bạn biết tất cả: ánh xạ nhân diện tích hay thể tích lên bao nhiêu lần, có lật hình hay không, và khi nó bằng 0 thì không có đường quay về.
