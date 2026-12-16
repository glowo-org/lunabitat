## Hai mũi tên rơi vào đâu

Đếm góc từ trục $x$ về phía trục $y$, như ở checkpoint 1. {% if mirror.frame == "paper" -%}
Trên giấy, với $y$ hướng lên, một đường thẳng đi lên về bên phải sẽ chỉ về phía $y$ dương, còn một đường đi xuống về bên phải chỉ về phía $y$ âm.
{%- else -%}
Trên màn hình, với $y$ hướng xuống, một đường thẳng đi lên về bên phải sẽ chỉ về phía $y$ **âm**, vì $y$ nhỏ đi khi bạn đi lên phía trên màn hình. Một đường đi xuống về bên phải chỉ về phía $y$ dương.
{%- endif %} Vậy trục đối xứng của bạn nằm ở góc $\varphi = {{ mirror.show.s }}^\circ$.

Trục đối xứng luôn nằm chính giữa một mũi tên và ảnh của nó. Nên một mũi tên ở góc $\alpha$ sẽ quay lại ở góc $2\varphi - \alpha$.

- $e_1$, ở $0^\circ$, rơi vào góc $2\varphi = {{ mirror.show.double }}^\circ$, tại điểm $({{ mirror.show.e1 | join(", ") }})$.
- $e_2$, ở $90^\circ$, rơi vào góc $2\varphi - 90^\circ = {{ mirror.show.e2_raw }}^\circ${% if mirror.show.e2_raw != mirror.show.e2_at %}, cùng hướng với ${{ mirror.show.e2_at }}^\circ${% endif %}, tại điểm $({{ mirror.show.e2 | join(", ") }})$.

$$
M = {{ mirror.show.M | tex }}
$$

![$Me_1$ và $Me_2$, nơi $e_1$ và $e_2$ (mờ) rơi tới. $e_1$ cách trục ${{ mirror.deg }}^\circ$ ở một phía, và $Me_1$ cách trục ${{ mirror.deg }}^\circ$ ở phía bên kia.](figure:mirrored)

Với một trục đối xứng ở góc $\varphi$ bất kỳ, cũng hai bước đó cho ra

$$
\begin{bmatrix} \cos 2\varphi & \sin 2\varphi \\ \sin 2\varphi & -\cos 2\varphi \end{bmatrix}
$$

Góc bị nhân đôi vì $e_1$ phải đi tới trục, rồi đi thêm một đoạn bằng thế nữa.

## Phép đối xứng không phải phép quay

![Phép quay $T$ một góc $2\varphi$ và phép đối xứng $M$ của bạn, tác động lên chữ F (nét đứt: trước). $e_1$ rơi vào cùng một chỗ; $e_2$ rơi vào hai điểm đối nhau, và chỉ phép đối xứng làm chữ F bị ngược.](figure:mirror_vs_turn)

Hãy nhìn hai mũi tên xanh dương: phép quay một góc $2\varphi = {{ mirror.show.double }}^\circ$, gọi là $T$, đưa $e_1$ tới cùng chỗ với phép đối xứng của bạn. Nên cột đầu của $M$ cũng là cột đầu của $T$. Hai ánh xạ khác nhau ở $e_2$, mũi tên màu cam.

$$
T = {{ mirror.show.turn | tex }} \qquad M = {{ mirror.show.M | tex }}
$$

Phép quay giữ $e_2$ đi trước $e_1$ một phần tư vòng, ở ${{ mirror.show.turn_e2_at }}^\circ$. Phép đối xứng đặt nó đi sau một phần tư vòng, ở ${{ mirror.show.e2_at }}^\circ$, điểm đối diện trên đường tròn. Vậy bước đi từ $e_1$ sang $e_2$ vòng theo một chiều trước phép đối xứng, và vòng theo chiều kia sau phép đối xứng. Tờ giấy đã bị lật mặt, và chữ viết trên đó đọc ngược. Không phép quay nào làm được điều đó, nên không ma trận quay nào là một phép đối xứng, dù góc của nó là bao nhiêu.

## Điểm $Q$

$Q = {{ mirror.show.on_basis }}$, và ảnh đối xứng của nó là

$$
M\,Q = {{ mirror.show.on_columns }} = {{ mirror.show.image | tex }}
$$

![$Q$ (rỗng) và $MQ$: thẳng qua bên kia trục đối xứng, cùng khoảng cách tới trục.](figure:point_mirrored)

## Phép lật trong quy trình huấn luyện

Hai phép lật của tăng cường dữ liệu (data augmentation) là phép đối xứng qua các trục toạ độ, và bạn viết được ma trận của chúng mà không cần hình phác. Phép lật trái-phải lấy trục $y$ làm trục đối xứng: $e_1$ rơi vào $-e_1$ còn $e_2$ đứng yên. Phép lật trên-dưới lấy trục $x$ làm trục đối xứng.

$$
\text{trái-phải:}\ \ \begin{bmatrix} -1 & 0 \\ 0 & 1 \end{bmatrix} \qquad \text{trên-dưới:}\ \ \begin{bmatrix} 1 & 0 \\ 0 & -1 \end{bmatrix}
$$

Đổi chiều của $y$ không làm trục nào di chuyển, nên hai ma trận này giống nhau dù $y$ hướng lên hay hướng xuống. Cũng như với phép quay, gốc toạ độ ở tâm bức ảnh.

Hãy thử bên dưới. Công cụ (widget) bắt đầu với $M$ của bạn. Kéo đầu mũi tên xanh dương tới $(-1, 0)$ và đầu mũi tên cam tới $(0, 1)$: đó là phép lật trái-phải, và chữ F bị ngược. Rồi đặt đầu mũi tên cam đi trước mũi tên xanh dương một phần tư vòng, như một phép quay sẽ làm: chữ F lại đọc bình thường.

![$M$ của bạn như một ánh xạ của {{ words.mirror_medium }}, $y$ {{ words.mirror_y }}. Mũi tên xanh dương là nơi $e_1$ rơi tới, mũi tên cam là nơi $e_2$ rơi tới; ma trận bên dưới lấy chúng làm các cột.](figure:flip_widget)

Một ảnh bị lật cần cẩn thận hơn một ảnh bị quay. Các điểm của nó vẫn đi qua $M$ như trước, nhưng phép đối xứng đổi trái thành phải, nên các nhãn có gọi tên một bên cũng phải được đổi cho nhau. Sau một phép lật trái-phải, điểm mốc có nhãn "mắt trái" lại nằm ở chỗ giờ trông như mắt phải. Quên việc này là một lỗi kinh điển trong ước lượng tư thế (pose estimation).

## Tiếp theo

Cho đến giờ, ánh xạ được mô tả bằng lời, và bạn dựng ma trận của nó. Giờ một chương trình đưa cho bạn ma trận, và bạn tìm ra lời mô tả.
