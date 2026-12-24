## Gấp đôi góc của trục đối xứng

Đếm góc từ trục $x$ về phía trục $y$, như ở checkpoint 1. {% if mirror.frame == "paper" -%}
Với $y$ hướng lên, một đường thẳng {{ words.mirror_slope }} về bên phải sẽ chỉ về phía $y$ {% if mirror.slope == "rises" %}dương{% else %}âm{% endif %},
{%- else -%}
Với $y$ hướng xuống, một đường thẳng {{ words.mirror_slope }} về bên phải sẽ chỉ về phía $y$ {% if mirror.slope == "rises" %}**âm**{% else %}dương{% endif %},
{%- endif %} nên trục đối xứng của bạn ở góc $\varphi = {{ mirror.show.s }}^\circ$.

Trục đối xứng nằm chính giữa một mũi tên và ảnh của nó. Vì vậy mũi tên ở góc $\alpha$ rơi vào góc $2\varphi - \alpha$:

- $e_1$, ở $0^\circ$, rơi vào góc $2\varphi = {{ mirror.show.double }}^\circ$, tại điểm $({{ mirror.show.e1 | join(", ") }})$.
- $e_2$, ở $90^\circ$, rơi vào góc $2\varphi - 90^\circ = {{ mirror.show.e2_raw }}^\circ${% if mirror.show.e2_raw != mirror.show.e2_at %}, cùng hướng với ${{ mirror.show.e2_at }}^\circ${% endif %}, tại điểm $({{ mirror.show.e2 | join(", ") }})$.

![$Me_1$ và $Me_2$, nơi $e_1$ và $e_2$ (mờ) rơi tới. $e_1$ và $Me_1$ đều cách trục đối xứng ${{ mirror.deg }}^\circ$, ở hai phía đối nhau.](figure:mirrored)

Với $Q = {{ mirror.show.on_basis }}$, ta được

$$
M = {{ mirror.show.M | tex }} \qquad M\,Q = {{ mirror.show.image | tex }}
$$

và với trục đối xứng ở góc $\varphi$ bất kỳ

$$
\begin{bmatrix} \cos 2\varphi & \sin 2\varphi \\ \sin 2\varphi & -\cos 2\varphi \end{bmatrix}
$$

## Phép đối xứng không phải phép quay

Lỗi hay gặp là tìm xong $e_1$ thì dừng, rồi viết ma trận của phép quay một góc $2\varphi$, gọi là $T$. Cột thứ nhất của nó giống của bạn, nhưng cột thứ hai thì ngược dấu:

$$
T = {{ mirror.show.turn | tex }}
$$

![Phép quay $T$ và phép đối xứng $M$ của bạn, tác động lên chữ F (nét đứt: trước). $e_1$ rơi vào cùng một chỗ, $e_2$ rơi vào hai điểm đối nhau.](figure:mirror_vs_turn)

Phép quay giữ $e_2$ đi trước $e_1$ một phần tư vòng; phép đối xứng đặt nó đi sau một phần tư vòng. Tờ giấy đã bị lật mặt, nên chữ viết trên đó bị ngược. Không phép quay nào làm được như vậy.

Phép lật trái-phải trong một quy trình huấn luyện là phép đối xứng qua trục $y$: $e_1$ rơi vào $-e_1$, còn $e_2$ đứng yên. Khi đó, những nhãn có gọi tên một bên cũng phải đổi cho nhau: điểm mốc (keypoint) "mắt trái" giờ nằm ở chỗ trông như mắt phải.

## Tiếp theo

Cho đến giờ, ánh xạ được mô tả bằng lời, và bạn dựng ma trận của nó. Giờ thì một chương trình đưa cho bạn ma trận, và bạn tìm ra lời mô tả.
