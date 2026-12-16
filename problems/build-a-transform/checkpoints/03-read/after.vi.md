## $e_1$ đi đâu

Cột đầu của $A$ là nơi $A$ đưa $e_1$ tới: điểm $({{ read.show.A.e1 | join(", ") }})$. Mũi tên đó vốn dài 1. Giờ độ dài của nó là

$$
\sqrt{ {{ read.show.A.squares }} } = {{ read.show.A.scale }}
$$

và đó là hệ số co giãn của $A$. Cột thứ hai, $({{ read.show.A.e2 | join(", ") }})$, dài đúng bằng thế, và đi trước cột đầu một phần tư vòng, từ $x$ về phía $y$. Đó đúng là chỗ một phép quay để $e_2$ lại so với $e_1$. Nên hình vuông đơn vị đi ra vẫn là một hình vuông, to hơn và bị xoay.

![Hình vuông đơn vị, và hình vuông mà $A$ biến nó thành, có hai cột của $A$ làm cạnh.](figure:square_grows)

Dạng của ma trận bảo đảm điều đó. Viết $s$ cho hệ số co giãn và $\theta$ cho góc của mũi tên $(a, b)$, đếm từ trục $x$ về phía trục $y$. Khi đó

$$
\begin{bmatrix} a & -b \\ b & a \end{bmatrix} = s \begin{bmatrix} \cos\theta & -\sin\theta \\ \sin\theta & \cos\theta \end{bmatrix} \qquad a = s\cos\theta \quad b = s\sin\theta
$$

Đây là phép quay của checkpoint 1 với mọi phần tử được nhân với $s$. Với $B$, cách đọc tương tự cho hệ số co giãn $\sqrt{ {{ read.show.B.squares }} } = {{ read.show.B.scale }}$.

## Góc và góc phần tư của nó

$\tan\theta = b / a$, nên rất dễ dừng lại ở $\theta = \arctan(b / a)$. Với ${{ read.show.front }}$, có $a$ dương, cách đó đúng. Với ${{ read.show.back }}$ nó cho ra

$$
\arctan\!\left(\tfrac{ {{ read.show[read.show.back].b }} }{ {{ read.show[read.show.back].a }} }\right) = {{ read.show[read.show.back].atan }}^\circ
$$

![${{ read.show.back }}e_1$ (xanh dương) và mũi tên mà $\arctan(b/a)$ mô tả (đỏ, nét đứt): chúng chỉ theo hai hướng ngược nhau. Cả hai góc đều đếm từ trục $x$ về phía trục $y$.](figure:atan_trap)

Đó là góc của một mũi tên ở nửa mặt phẳng có $x$ dương. Nhưng ${{ read.show.back }}$ đưa $e_1$ tới $({{ read.show[read.show.back].e1 | join(", ") }})$, nơi $x$ âm. Thương $b / a$ không phân biệt được $(a, b)$ với $(-a, -b)$, hai mũi tên chỉ theo hai hướng ngược nhau. Nên arctan đúng khi $a > 0$, và lệch $180^\circ$ khi $a < 0$. Mũi tên của ${{ read.show.back }}$ ở góc ${{ read.show[read.show.back].towards_y }}^\circ$.

Hàm `atan2(b, a)` có ra là để giải quyết việc này. Nó nhận $b$ và $a$ riêng rẽ, xét dấu của cả hai, và trả về góc của mũi tên $(a, b)$ ở đúng góc phần tư. Trong code, góc của một ma trận đồng dạng (similarity) `M` là `np.arctan2(M[1, 0], M[0, 0])`, không bao giờ là arctan của một thương.

## Chiều nào là dương

Góc của mũi tên $(a, b)$ được đếm từ $x$ về phía $y$. Với mắt nhìn, tức là quay {{ words.read_towards_y }} {% if read.frame == "paper" %}trên giấy, với $y$ hướng lên{% else %}trên màn hình, với $y$ hướng xuống{% endif %}. {% if read.show.sign > 0 -%}
Trang này gọi chiều đó là dương, nên hai góc giữ nguyên: ${{ read.show.A.angle }}^\circ$ cho $A$ và ${{ read.show.B.angle }}^\circ$ cho $B$.
{%- else -%}
Trang này gọi chiều kia là dương, tức {{ words.read_sense }}, nên cả hai góc đổi dấu: ${{ read.show.A.angle }}^\circ$ cho $A$ và ${{ read.show.B.angle }}^\circ$ cho $B$.
{%- endif %}

![Hai đáp án của bạn: góc từ trục $x$ tới từng cột đầu, với dấu mà trang này gán cho nó.](figure:read_both)

Góc của ${{ read.show.negative }}$ là âm. Một góc tìm chỉ từ cos, như góc giữa hai bộ mô tả (descriptor) trong *Nearest by Distance, Nearest by Angle*, thì không bao giờ âm: $\cos\theta = a / s$ cho biết mũi tên đã quay bao xa, chứ không cho biết quay theo chiều nào. Dấu của $b$ cho biết chiều đó{% if read.show.sign < 0 %}, và ở đây quy ước đảo ngược nó{% endif %}.

## Hệ số co giãn là một căn bậc hai

Với $A$, $a^2 + b^2 = {{ read.show.A.norm2 }}$. Khi chưa lấy căn, đây là hệ số của **diện tích**: hình vuông đơn vị thành một hình vuông cạnh ${{ read.show.A.scale }}$, có diện tích là {{ read.show.A.norm2 }}. Độ dài tăng theo căn bậc hai của nó.

## Tiếp theo

Một phép quay, một phép đối xứng và một phép co giãn như phép này đều giữ mọi hình vuông là hình vuông. Ánh xạ cuối cùng của bài này thì không.
