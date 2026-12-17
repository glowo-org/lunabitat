## Kết quả cho thấy điều gì

$$
B = {{ B | tex }}
$$

Các cột của nó là nơi bước này đưa $e_1 = (1, 0)$ và $e_2 = (0, 1)$ tới: $\left({{ show.e1[1:-1] }}\right)$ và $\left({{ show.e2[1:-1] }}\right)$.

![Nơi $e_1$ và $e_2$ (mờ) rơi tới. Bên trái: trên màn hình của bạn, $y$ hướng xuống, qua $B$. Bên phải: trên giấy kẻ ô, $y$ hướng lên, qua $B'$, ma trận của cùng lời mô tả đó trên giấy. Bước biến đổi giống nhau ở cả hai bên: cùng một đường thẳng, một phép quay hay một đoạn trượt. Nhưng $e_2$ hướng xuống trên màn hình và hướng lên trên giấy, nên nó rơi vào chỗ khác, và ma trận thay đổi.](figure:landed)

{% if kind == "turn" -%}
Trên màn hình, với $y$ hướng xuống, một mũi tên quay từ chiều dương trục $x$ về phía chiều dương trục $y$ sẽ đi theo chiều kim đồng hồ. Phép quay của bạn đi {{ words.sense }}, nên nó {{ "cộng thêm" if show.t > 0 else "bớt đi" }} ${{ deg }}^\circ$ {{ "vào" if show.t > 0 else "khỏi" }} góc của mọi mũi tên (góc đếm từ chiều dương trục $x$ về phía chiều dương trục $y$). Trên đường tròn đơn vị, $e_1$ đi từ $0^\circ$ tới ${{ show.t }}^\circ$, và $e_2$ từ $90^\circ$ tới ${{ show.t_e2 }}^\circ$.
{%- elif kind == "mirror" -%}
Trên màn hình, với $y$ hướng xuống, một đường thẳng mà bạn thấy chạy từ {{ words.runs }} sẽ đi về phía $y$ {{ "dương" if show.s > 0 else "âm" }} khi nó đi sang phải. Đếm từ chiều dương trục $x$ về phía chiều dương trục $y$, nó nằm ở góc ${{ show.s }}^\circ$. Phép đối xứng giữ nguyên góc giữa một mũi tên và đường thẳng, và đưa mũi tên sang phía bên kia của đường thẳng. Vậy trên đường tròn đơn vị, $e_1$ đi từ $0^\circ$ tới ${{ show.double }}^\circ$, gấp đôi góc của đường thẳng, và $e_2$ từ $90^\circ$ tới ${{ show.e2_at }}^\circ$.
{%- elif axis == "x" -%}
Trên màn hình, với $y$ hướng xuống, điểm ở phía trên gốc toạ độ ${{ dist }}$ đơn vị là $({{ show.start | join(', ') }})$, và nó trượt tới $({{ show.end | join(', ') }})$. Phép trượt dọc $x$ dời một điểm đi $k$ lần $y$ của nó, nên $k \cdot {{ "(" ~ show.across ~ ")" if show.across < 0 else show.across }} = {{ show.move }}$ và $k = {{ show.k }}$. $e_1$ nằm trên trục nên đứng yên. $e_2$ có $y = 1$, nên nó rơi vào $(k, 1)$.
{%- else -%}
Trên màn hình, với $y$ hướng xuống, một điểm mà bạn thấy đi {{ words.toward }} sẽ đi về phía $y$ {{ "dương" if show.move > 0 else "âm" }}: điểm $({{ show.start | join(', ') }})$ trượt tới $({{ show.end | join(', ') }})$. Phép trượt dọc $y$ dời một điểm đi $k$ lần $x$ của nó, nên $k \cdot {{ show.across }} = {{ show.move }}$ và $k = {{ show.k }}$. $e_2$ nằm trên trục nên đứng yên. $e_1$ có $x = 1$, nên nó rơi vào $(1, k)$.
{%- endif %}

Một nửa đáp án nằm ở hướng của $y$. Trên giấy kẻ ô, với $y$ hướng lên, cùng lời mô tả đó cho một ma trận khác:

$$
B' = {{ show.other_frame | tex }}
$$

Nếu checkpoint này khó hơn mức đáng lẽ, bài luyện tập dành cho nó là *Rotation, Scale, Shear, Mirror*.

## Tiếp theo

Cả hai bước của quy trình gộp thành một ma trận.
