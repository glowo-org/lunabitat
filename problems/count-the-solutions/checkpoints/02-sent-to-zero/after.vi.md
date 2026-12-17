## Điểm nằm trên ba đường thẳng

Gọi ba thành phần của $p$ là $x$, $y$ và $w$. Hai hàng khác không của $R$ nói rằng

$$
{{ show.R_rows[0] }} = 0 \qquad {{ show.R_rows[1] }} = 0
$$

Có hai phần tử trụ, nên có một biến tự do, ${{ show.free_R }}$. Cho nó bằng 1:

$$
p = {{ show.point | tex }}
$$

{% if mode == "meet" -%}
Nó kết thúc bằng 1, nên nó đã là một điểm ảnh: ${{ show.pixel }}$. Cả ba vạch kẻ làn đường đều đi qua nó. Trên mặt đường, các vạch kẻ song song với nhau. Camera nhìn dọc theo con đường, và trong ảnh các vạch chụm lại ở đúng điểm ảnh này: **điểm tụ (vanishing point)** của làn đường. Mọi bội của vectơ này, chẳng hạn ${{ show.point_other | tex }}$, đều là cùng một điểm và cũng là một cơ sở tốt như vậy.

![Lại là ba đường thẳng của bạn, giờ có số, và điểm ảnh nơi chúng gặp nhau.](figure:vanishing_point)
{%- else -%}
Nó kết thúc bằng 0. Không điểm ảnh nào nằm trên cả ba đường, vì ba đường song song: khung hình này chụp con đường từ ngay phía trên, và các vạch kẻ làn không bao giờ chụm lại. Thứ chúng có chung là hướng, ${{ show.direction }}$, và vectơ này nói đúng điều đó. Đây là **điểm ở vô cực (point at infinity)** của bài *Normals, Areas and Lines Through Points*, mà ở đó nó xuất hiện từ tích có hướng của hai đường thẳng song song.

![Lại là ba đường thẳng của bạn, giờ có số. Chúng song song, và mũi tên xanh lục $d$ chỉ hướng chung của chúng: hai thành phần đầu của $p$.](figure:vanishing_point)
{%- endif %}

Không gian null của $A$ có số chiều bằng 1. Trong không gian của $(x, y, w)$, nó là một đường thẳng qua gốc toạ độ, và cả đường thẳng đó chỉ ứng với một điểm duy nhất của ảnh.

Bài *Undoing a Warp* kết thúc ở chính câu hỏi này cho một ma trận ba hàng, và trả lời bằng một tích có hướng: một vectơ vuông góc với hai hàng. Cách đó cũng dùng được ở đây. $l_1 \times l_2 = ({{ show.cross12 | join(', ') }})$ là một bội của $p$ của bạn, và đường thẳng thứ ba đi qua nó vì đường đó là tổ hợp của hai đường đầu. Nhưng tích có hướng cần các vectơ có đúng ba thành phần, và nó chỉ cho ra một vectơ. $R$ dùng được cho ma trận có kích thước bất kỳ, và nó cho bạn thấy khi nào một vectơ là không đủ.

## Các điểm của một đường thẳng

Một ma trận chỉ có một hàng chỉ cần một bước: chia cho phần tử khác không đầu tiên.

$$
\begin{bmatrix} {{ show.first_R | join(' & ') }} \end{bmatrix}
$$

Một phần tử trụ, nên có hai biến tự do, ${{ show.first_free[0] }}$ và ${{ show.first_free[1] }}$, và hai nghiệm đặc biệt:

$$
{{ show.line[0] | tex }} \qquad {{ show.line[1] | tex }}
$$

{% if swap -%}
Nghiệm thứ nhất kết thúc bằng 0: nó là điểm ở vô cực theo hướng ${{ show.line_direction }}$, hướng mà $l_1$ chạy theo. Nghiệm thứ hai kết thúc bằng 1: nó là điểm ảnh ${{ show.line_pixel }}$, nơi $l_1$ cắt trục $y$.
{%- else -%}
Nghiệm thứ nhất kết thúc bằng 0: nó là điểm ở vô cực theo hướng ${{ show.line_direction }}$, hướng mà $l_1$ chạy theo. Nghiệm thứ hai kết thúc bằng 1: nó là điểm ảnh ${{ show.line_pixel }}$, nơi $l_1$ cắt trục $x$.
{%- endif %}

![Riêng đường thẳng $l_1$, và hai nghiệm đặc biệt của nó: điểm ảnh nơi nó cắt một trục, và mũi tên $d$, hai thành phần đầu của nghiệm đặc biệt kết thúc bằng 0: hướng của $l_1$.](figure:points_of_a_line)

Hai điểm khác nhau bất kỳ của $l_1$ cũng là một cơ sở tốt như vậy{% if mode == "meet" %}, và điểm tụ có thể là một trong hai điểm đó{% endif %}.

Vậy không gian null của một đường thẳng là tập các điểm của nó, và nó có số chiều bằng 2. Một vectơ không thể là cơ sở của nó: mọi bội của một vectơ đều là cùng một điểm. Đó là lý do cần hai điểm để xác định một đường thẳng. Theo chiều ngược lại, tích có hướng $p \times q$ của hai điểm cho ra đường thẳng đi qua chúng.

## Các mặt phẳng đi qua ba điểm

$$
M = {{ M | tex }} \qquad \text{rút gọn thành} \qquad {{ show.RM | tex }}
$$

Các phần tử trụ nằm ở cột {{ show.M_pivots | replace(' and ', ' và ') }}: hạng {{ show.M_rank }}.

{% if space == "plane" -%}
Bốn ẩn và ba phần tử trụ để lại một biến tự do, {{ show.M_free | replace(' and ', ' và ') }}, và một nghiệm đặc biệt:

$$
{{ show.planes[0] | tex }}{% if show.planes[0] != show.planes_whole[0] %} \qquad \text{hoặc một bội của nó, chẳng hạn} \qquad {{ show.planes_whole[0] | tex }}{% endif %}
$$

Đó là mặt phẳng ${{ show.plane_eqs[0] }}$. Hãy thay từng điểm trong ba điểm của bạn vào để kiểm tra.

![Ba điểm của bạn trong không gian, và mặt phẳng duy nhất đi qua chúng (xanh lục). Các đường nét đứt thả từng điểm xuống mặt sàn $Z = 0$.](figure:planes_through_points)

Ba điểm không thẳng hàng nằm trên đúng một mặt phẳng. Không gian null có số chiều bằng 1: nó chính là mặt phẳng đó, cùng với tỉ lệ tự do của nó.

Có một lối tắt mà bạn đã biết: pháp tuyến của tam giác $P_1 P_2 P_3$ là $(P_2 - P_1) \times (P_3 - P_1) = ({{ show.normal | join(', ') }})$, và ba thành phần đầu của vectơ của bạn là một bội của nó.
{%- else -%}
Hàng thứ ba đã trở thành 0. Bốn ẩn và hai phần tử trụ để lại hai biến tự do, {{ show.M_free | replace(' and ', ' và ') }}, và hai nghiệm đặc biệt:

$$
{{ show.planes[0] | tex }} \qquad {{ show.planes[1] | tex }}
$$

Khi nhân lên thành số nguyên, chúng là các mặt phẳng $\pi_1: {{ show.plane_eqs[0] }}$ và $\pi_2: {{ show.plane_eqs[1] }}$. Mỗi mặt phẳng đều đi qua cả ba điểm, và mọi tổ hợp của hai mặt phẳng đó cũng vậy.

![Ba điểm của bạn trong không gian nằm trên một đường thẳng (nét đứt). Mọi mặt phẳng đi qua đường thẳng đó đều đi qua cả ba điểm; hình vẽ ba trong số đó, như các trang sách quanh gáy sách.](figure:planes_through_points)

Hạng giảm xuống 2 vì ba điểm của bạn nằm trên một đường thẳng trong không gian: $P_2 - P_1$ và $P_3 - P_1$ song song, và tích có hướng của chúng, tức pháp tuyến mà một tam giác lẽ ra có, bằng $(0, 0, 0)$. Hãy xoay một mặt phẳng quanh đường thẳng đó như một cánh cửa quay trên bản lề: ở mọi vị trí, nó vẫn đi qua ba điểm. Code khớp một mặt phẳng qua ba điểm từ camera độ sâu không có gì để trả về ở đây. Nó phải nhận ra biến tự do thứ hai, bỏ ba điểm này và chọn ba điểm khác.
{%- endif %}

<!-- page -->

## Số cột trừ hạng

- Ba đường thẳng, $A$: 3 ẩn, hạng 2, không gian null có số chiều 1.
- Một đường thẳng, $l_1$: 3 ẩn, hạng 1, không gian null có số chiều 2.
- Ba điểm, $M$: 4 ẩn, hạng {{ show.M_rank }}, không gian null có số chiều {{ show.M_free_count }}.

Mỗi phần tử trụ ràng buộc một ẩn với các ẩn khác, và mỗi ẩn không có phần tử trụ thì tự do:

$$
\text{số chiều của không gian null} = \text{số cột} - \text{hạng}
$$

Mỗi phương trình độc lập lấy đi một chiều, còn một phương trình lặp lại các phương trình khác thì không lấy đi chiều nào.

## Ba chỗ dễ sai

- **Dấu của cột tự do.** Bạn giải hàng ${{ show.R_rows[0] }} = 0$ theo $x$ bằng cách chuyển số hạng còn lại sang vế bên kia của dấu bằng, và ở đó nó đổi dấu. Nếu bạn chép nguyên cột tự do của $R$, bạn được ${{ show.point_copied | tex }}$, và nó không nằm trên $l_1$.
- **Chuyển vị.** Checkpoint 1 kết thúc bằng cách các đường thẳng của bạn phụ thuộc vào nhau. Chuyển hết sang một vế, nó thành ${{ show.left_sum }} = 0$. Ba hệ số đó, ${{ show.left | tex }}$, cũng là một vectơ bị đưa về 0, nhưng bởi $A^\top$, ma trận có các cột là các đường thẳng. Vectơ đó cho biết các đường thẳng phụ thuộc vào nhau thế nào. Nó không phải một điểm nằm trên chúng.
- **Một vectơ thay cho hai.** Khi có hai biến tự do, không gian null là một mặt phẳng qua gốc toạ độ, và một vectơ đơn lẻ chỉ sinh ra một đường thẳng trong mặt phẳng đó.

## Tiếp theo

Tất cả những điều trên đều có vế phải toàn số 0. Checkpoint tiếp theo đặt các con số vào đó.
