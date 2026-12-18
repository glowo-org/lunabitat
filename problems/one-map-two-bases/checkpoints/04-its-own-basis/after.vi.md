{%- set sh = own.show -%}
{%- set fwd = own.mode == "forward" -%}
## Ánh xạ của bạn trên lưới riêng của nó

Cơ sở của bạn viết thành các cột của một ma trận, và nghịch đảo của nó:

$$
P = {{ sh.P | tex }} \qquad P^{-1} = {{ sh.Pinv | tex }}
$$

{% if fwd -%}
Ma trận của ánh xạ của bạn trong cơ sở $(u, v)$ là

$$
D = P^{-1} A\,P = {{ sh.Pinv | tex }} {{ sh.AP | tex }} = {{ sh.D | tex }}
$$

trong đó ma trận thứ hai là $AP$. Các cột của nó là $Au = ({{ sh.Au | join(", ") }})$ và $Av = ({{ sh.Av | join(", ") }})$: những điểm mà $u$ và $v$ được đưa tới, theo toạ độ thông thường. Sau đó $P^{-1}$ viết mỗi điểm theo toạ độ $(u, v)$, và đó là các cột của $D$:

$$
A u = {{ sh.lands[0] }} \qquad A v = {{ sh.lands[1] }}
$$
{%- else -%}
Hai dòng $u \mapsto \dots$, $v \mapsto \dots$ của đề bài cho các cột của ma trận của ánh xạ của bạn trong cơ sở $(u, v)$:

$$
D = {{ sh.D | tex }}
$$

Để áp ánh xạ lên một điểm theo toạ độ thông thường, hãy chuyển điểm đó lên lưới bằng $P^{-1}$, áp $D$, rồi chuyển về bằng $P$:

$$
A = P\,D\,P^{-1} = {{ sh.PD | tex }} {{ sh.Pinv | tex }} = {{ sh.A | tex }}
$$

trong đó ma trận thứ nhất là $PD$. Hãy kiểm tra trên cơ sở: $Au = ({{ sh.Au | join(", ") }})$, và đó là ${{ sh.lands[0] }}$. Tương tự, $Av = ({{ sh.Av | join(", ") }})$ là ${{ sh.lands[1] }}$.
{%- endif %}

{% if own_same_cell -%}
![Ánh xạ của bạn trên lưới của $u$ và $v$. Nó đưa $u$ tới $v$ và $v$ tới $u$, nên ô lưới rơi đúng vào chính nó: ô tím phủ lên ô nét đứt, $Au$ nằm trên $v$ mờ, và $Av$ nằm trên $u$ mờ. Điểm rỗng là $q$, và điểm đặc là chỗ nó được đưa tới.](figure:own_before_after)
{%- else -%}
![Ánh xạ của bạn trên lưới của $u$ và $v$. Nét đứt và mờ: một ô của lưới, $u$ và $v$ trước khi áp ánh xạ. Tím, xanh lam và cam: chỗ chúng được đưa tới. Điểm rỗng là $q$, và điểm đặc là chỗ nó được đưa tới.](figure:own_before_after)
{%- endif %}

{% if sh.kind == "stretch" -%}
Bốn con số của $A$ không cho thấy điều đó, nhưng trên lưới riêng của nó, ánh xạ của bạn chỉ là một **phép co giãn (stretch)**: {% if sh.D[0][0] == 1 %}không có gì thay đổi dọc theo $u${% else %}mọi thứ dọc theo $u$ được nhân với ${{ sh.D[0][0] }}${% endif %}, và {% if sh.D[1][1] == 1 %}không có gì thay đổi dọc theo $v${% else %}mọi thứ dọc theo $v$ được nhân với ${{ sh.D[1][1] }}${% endif %}.{% if sh.D[0][0] < 0 or sh.D[1][1] < 0 %} Một hệ số âm đặt ô lưới sang phía bên kia của gốc toạ độ theo hướng đó.{% endif %}
{%- elif sh.kind == "shear" -%}
Trên lưới riêng của nó, ánh xạ của bạn là một **phép trượt (shear)**: {% if sh.D[0][1] != 0 %}$u$ đứng yên, còn $v$ trượt dọc theo hướng của $u${% else %}$v$ đứng yên, còn $u$ trượt dọc theo hướng của $v${% endif %}. Mỗi điểm trượt dọc theo một họ đường lưới, và nó càng ở xa đường lưới đi qua gốc toạ độ thì trượt càng xa.
{%- else -%}
Trên lưới riêng của nó, ánh xạ của bạn làm hai hướng **đổi chỗ cho nhau**: $u$ được đưa tới một bội của $v$, và $v$ được đưa tới một bội của $u$. Các đường của họ này trở thành các đường của họ kia.
{%- endif %}

## Điểm $q$

Điểm $q$ là ${{ sh.x_recipe }}$ trên lưới, và là $({{ sh.x | join(", ") }})$ theo toạ độ thông thường. Trên lưới, ánh xạ là $D$:

$$
D {{ sh.c | tex }} = {{ sh.Dc | tex }}
$$

Vậy $q$ được đưa tới ${{ sh.land_recipe }}$. Theo toạ độ thông thường, đó là điểm $Aq = ({{ sh.land | join(", ") }})$. {% if fwd %}Nhiệm vụ hỏi đáp án thứ nhất trong hai đáp án này, toạ độ $({{ sh.Dc | join(", ") }})$ trên lưới. $({{ sh.land | join(", ") }})$ là cùng điểm đó, viết theo toạ độ thông thường.{% else %}Nhiệm vụ hỏi đáp án thứ hai trong hai đáp án này. $({{ sh.Dc | join(", ") }})$ là cùng điểm đó, viết trên lưới.{% endif %}

## Một phương trình đứng sau cả hai công thức

Nhân $D = P^{-1} A P$ với $P$ từ bên trái:

$$
A\,P = P\,D = {{ sh.AP | tex }}
$$

Cả hai vế đều cho biết $u$ và $v$ được đưa tới đâu, theo toạ độ thông thường. Ở vế trái, $A$ được áp lên $u$ và lên $v$. Ở vế phải, các cột của $D$ được dùng làm công thức pha chế trên $u$ và $v$. Giải phương trình này theo $D$, bạn được $P^{-1} A P$. Giải nó theo $A$, bạn được $P D P^{-1}$.

Khi $P$ và $P^{-1}$ đổi chỗ cho nhau, bạn được một ma trận khác:

$$
{% if fwd %}P\,A\,P^{-1}{% else %}P^{-1} D\,P{% endif %} = {{ sh.other_way | tex }}
$$

Phép thử ở phần ghi chú cho thấy nó sai: {% if fwd %}các cột của nó không cho biết $u$ và $v$ được đưa tới đâu{% else %}nó không đưa $u$ và $v$ tới hai điểm của đề bài{% endif %}.

## Vì sao lại đi tìm một cơ sở như vậy

Một ma trận dễ dùng khi nó đơn giản. Ở hình mở đầu, ma trận trong cơ sở $(u, v)$ là ma trận đường chéo: ánh xạ chỉ kéo giãn dọc theo $u$ và dọc theo $v$. Áp một ánh xạ như vậy năm lần cũng không khó hơn áp nó một lần, vì mỗi toạ độ chỉ việc được nhân năm lần với hệ số riêng của nó. Những hướng mà một ánh xạ chỉ kéo giãn được gọi là **vectơ riêng (eigenvector)**. Một khối sau của lộ trình này chỉ cách tìm chúng, và những ánh xạ nào không có vectơ riêng nào.

Trước đó, cơ sở sẽ được cho sẵn, như ở đây, hoặc chính bài toán gợi ý nó: màu xám và hai hướng màu cho một điểm ảnh, các trục của một máy ảnh cho một chuyển động.

## Luyện gì tiếp theo

- Một lượt làm bài khác của bài này cho bạn các quy ước khác ở checkpoint 3 và một loại ánh xạ khác ở checkpoint 4, có thể theo chiều ngược lại.
- Nếu phần nghịch đảo là phần chậm, hãy quay lại *Undoing a Warp*. Nếu thứ tự các thừa số là phần chậm, hãy quay lại *Order of Composition*.
- Các bài tiếp theo của khối này nói về những cơ sở mà nghịch đảo không cần tính: các vectơ đơn vị vuông góc với nhau, như các trục của một máy ảnh.
