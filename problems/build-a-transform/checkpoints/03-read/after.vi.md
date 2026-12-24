## Cột thứ nhất là một mũi tên

Cột thứ nhất của $A$ là nơi $A$ đưa $e_1$ tới: mũi tên $({{ read.show.A.e1 | join(", ") }})$. Lúc đầu, $e_1$ dài 1 và nằm trên trục $x$. Vì vậy độ dài của mũi tên là hệ số co giãn (scale), và hướng của nó là góc quay:

$$
\text{hệ số của } A = \sqrt{ {{ read.show.A.squares }} } = {{ read.show.A.scale }} \qquad \text{hệ số của } B = \sqrt{ {{ read.show.B.squares }} } = {{ read.show.B.scale }}
$$

![Hai đáp án của bạn: góc từ trục $x$ tới cột thứ nhất của mỗi ma trận, với dấu theo quy ước của trang này.](figure:read_both)

Cột thứ hai không cho biết thêm gì. Gọi $s$ là độ dài của mũi tên $(a, b)$ và $\theta$ là góc của nó, đếm từ trục $x$ về phía trục $y$. Khi đó $a = s\cos\theta$ và $b = s\sin\theta$, và ma trận chính là phép quay của checkpoint 1 với mọi phần tử được nhân với $s$:

$$
\begin{bmatrix} a & -b \\ b & a \end{bmatrix} = s \begin{bmatrix} \cos\theta & -\sin\theta \\ \sin\theta & \cos\theta \end{bmatrix}
$$

Khi $\theta = 0$, chỉ còn lại phép co giãn:

$$
\begin{bmatrix} s & 0 \\ 0 & s \end{bmatrix}
$$

Nếu hai số trên đường chéo khác nhau, $x$ và $y$ được kéo giãn với hai hệ số khác nhau.

## Tìm góc phải xét cả hai dấu

$\tan\theta = b / a$, nên rất dễ dừng lại ở $\arctan(b / a)$. Với ${{ read.show.front }}$, có $a$ dương, cách đó đúng. Với ${{ read.show.back }}$, nó cho ra ${{ read.show[read.show.back].atan }}^\circ$, trong khi mũi tên ở góc ${{ read.show[read.show.back].towards_y }}^\circ$.

![${{ read.show.back }}e_1$ (xanh dương) và mũi tên mà $\arctan(b/a)$ mô tả (đỏ, nét đứt). Cả hai góc đều đếm từ trục $x$ về phía trục $y$.](figure:atan_trap)

Thương $b / a$ không phân biệt được $(a, b)$ với $(-a, -b)$, mũi tên theo hướng ngược lại. Hàm `atan2(b, a)` xét dấu của cả hai số và cho ra góc đúng. Code của một bộ theo dõi đọc góc của ma trận `M` bằng `np.arctan2(M[1, 0], M[0, 0])`.

Với mắt nhìn, quay từ trục $x$ về phía trục $y$ là quay {{ words.read_towards_y }} {% if read.frame == "paper" %}trên giấy, với $y$ hướng lên{% else %}trên màn hình, với $y$ hướng xuống{% endif %}. {% if read.show.sign > 0 -%}
Trang này coi chiều đó là dương, nên hai góc giữ nguyên:
{%- else -%}
Trang này coi chiều kia là dương, nên cả hai góc đổi dấu:
{%- endif %} ${{ read.show.A.angle }}^\circ$ với $A$ và ${{ read.show.B.angle }}^\circ$ với $B$.

## Tiếp theo

Phép quay, phép đối xứng và phép co giãn như ở đây đều biến hình vuông thành hình vuông. Ánh xạ cuối cùng của bài này thì không.
