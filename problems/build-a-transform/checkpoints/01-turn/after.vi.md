## Hai điểm rơi

{% if turn.frame == "paper" -%}
Trên giấy, với $y$ hướng lên, một mũi tên xoay từ chiều dương trục $x$ về phía chiều dương trục $y$ sẽ đi ngược chiều kim đồng hồ.
{%- else -%}
Trên màn hình, với $y$ hướng xuống, chiều dương trục $y$ chỉ về phía đáy màn hình. Nên một mũi tên xoay từ chiều dương trục $x$ về phía chiều dương trục $y$ sẽ đi **theo chiều kim đồng hồ** khi bạn nhìn vào nó.
{%- endif %} Phép quay của bạn đi {{ words.turn_sense }}, nên nó {% if turn.show.t > 0 %}xoay mọi mũi tên theo chiều đó và cộng thêm ${{ turn.deg }}^\circ$ vào góc của nó{% else %}xoay mọi mũi tên theo chiều ngược lại và bớt đi ${{ turn.deg }}^\circ$ khỏi góc của nó{% endif %}.

- $e_1$ bắt đầu ở $0^\circ$ và rơi vào góc ${{ turn.show.t }}^\circ$, tại điểm $({{ turn.show.e1 | join(", ") }})$.
- $e_2$ bắt đầu ở $90^\circ$ và rơi vào góc ${{ turn.show.t_e2 }}^\circ$, tại điểm $({{ turn.show.e2 | join(", ") }})$.

Đặt hai điểm rơi cạnh nhau, bạn có ma trận:

$$
R = {{ turn.show.R | tex }}
$$

![Bên trái: phép quay của bạn. $Re_1$ và $Re_2$ là nơi $e_1$ và $e_2$ (mờ) rơi tới, vẫn cách nhau một phần tư vòng. Bên phải: cùng ma trận đó, vẽ với $y$ hướng theo chiều ngược lại.](figure:turned)

## Một ma trận, hai hình vẽ

Gọi $\theta$ là góc mà phép quay cộng vào mọi mũi tên, đếm từ trục $x$ về phía trục $y$ như trên. Góc của bạn là $\theta = {{ turn.show.t }}^\circ$. Khi đó $e_1$ rơi vào góc $\theta$, $e_2$ rơi vào góc $90^\circ + \theta$, và ma trận của phép quay là

$$
\begin{bmatrix} \cos\theta & -\sin\theta \\ \sin\theta & \cos\theta \end{bmatrix}
$$

Đây chính là ma trận quay (rotation matrix) trong các bảng công thức. Bạn không cần học thuộc dấu trừ nằm ở đâu. Với một góc $\theta$ dương và nhỏ, $e_2$ rời trục $y$ về phía có $x$ âm, nên điểm rơi của nó có $x$ âm.

Giờ hãy nhìn hai nửa của hình. Chúng thể hiện cùng bốn con số. Trên {{ words.turn_medium }} của bạn, phép quay trông như đi {{ words.turn_sense }}; trên {{ words.turn_other_medium }}, cùng ma trận đó lại quay hình {{ words.turn_other_sense }}. Ma trận không biết nó sẽ được vẽ ra thế nào. Vì vậy bạn không thể tin "góc" (angle) của một thư viện cho đến khi biết quy ước của nó. Chẳng hạn `cv2.getRotationMatrix2D` của OpenCV coi một góc là dương khi ảnh quay ngược chiều kim đồng hồ trên màn hình, và với góc dương thì ma trận của nó có dấu trừ ở hàng dưới. Để chắc chắn, hãy đưa $e_1$ qua ma trận và xem nó rơi vào đâu.

## Lỗi dễ mắc

Nếu bạn đặt dấu trừ vào sin còn lại, bạn sẽ được

$$
{{ turn.show.back | tex }}
$$

Cột đầu của nó cho biết nó đưa $e_1$ tới đâu: tới $({{ turn.show.back_e1 | join(", ") }})$, tức là ${{ turn.deg }}^\circ$ vòng quanh đường tròn theo chiều ngược lại. Đây cũng là một ma trận quay: phép quay ngược, phép hoàn tác phép quay của bạn. Không con số nào trong bốn số của nó trông sai, và đó là lý do lỗi này rất phổ biến.

## Điểm đi theo cơ sở

$K = {{ turn.show.on_basis }}$, nên sau phép quay nó ở

$$
R\,K = {{ turn.show.on_columns }} = {{ turn.show.image | tex }}
$$

![$K$ (rỗng) và $RK$: cùng khoảng cách tới gốc, được quay ${{ turn.deg }}^\circ$ như $e_1$ và $e_2$.](figure:point_rides)

{% if turn.frame == "image" -%}
Một quy trình tăng cường dữ liệu (data augmentation) phải làm đúng việc này với các nhãn của nó. Khi nó quay một ảnh huấn luyện, mọi điểm mốc và mọi góc của khung bao (bounding box) đều phải đi qua cùng một ma trận. Nếu không, các nhãn sẽ không còn nằm trên những thứ chúng gọi tên. Ở đây gốc toạ độ được đặt ở tâm bức ảnh. Nếu gốc ở góc trên bên trái, như chỉ số điểm ảnh vẫn đặt, thì phép quay quanh tâm còn cần thêm một phép tịnh tiến. Một bài sau trong khối này sẽ nói về nó.
{%- else -%}
Một quy trình huấn luyện quay ảnh một góc ngẫu nhiên (tăng cường dữ liệu, data augmentation) phải làm đúng việc này với các nhãn của nó: mọi điểm mốc (keypoint) và mọi góc của khung bao (bounding box) đều đi qua cùng ma trận với bức ảnh, nếu không các nhãn sẽ không còn nằm trên những thứ chúng gọi tên. Quy trình đó làm việc trong toạ độ ảnh, nơi $y$ hướng xuống. Ở đó, một phép quay trông như đi {{ words.turn_sense }} lại có ma trận của lỗi ở trên: dấu trừ chuyển sang sin còn lại.
{%- endif %}

## Tiếp theo

Phép quay di chuyển tờ giấy mà không nhấc nó lên. Ánh xạ tiếp theo nhấc tờ giấy lên rồi úp mặt nó xuống.
