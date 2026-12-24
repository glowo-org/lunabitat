{%- set sh = own.show -%}
{%- set fwd = own.mode == "forward" -%}
## Một phương trình, hai công thức

Viết $u$ và $v$ thành các cột của $P$. Khi đó có hai cách nói $u$ và $v$ được đưa tới đâu, đều theo toạ độ thông thường:

$$
A\,P = P\,D = {{ sh.AP | tex }}
$$

Ở vế trái, $A$ tác động lên $u$ và lên $v$. Ở vế phải, các cột của $D$ là công thức pha chế, và $P$ làm theo: $Au = {{ sh.lands[0] }}$ và $Av = {{ sh.lands[1] }}$.

{% if fwd -%}
Bạn biết $A$ và cần $D$. Hãy nhân với $P^{-1}$ từ bên trái:

$$
D = P^{-1} A\,P = {{ sh.Pinv | tex }} {{ sh.AP | tex }} = {{ sh.D | tex }}
$$

Nếu biết $D$ và cần $A$, hãy nhân với $P^{-1}$ từ bên phải: đó chính là $A = P D P^{-1}$ của checkpoint 2.
{%- else -%}
Bạn biết $D$, nhờ hai dòng trong đề bài, và cần $A$. Hãy nhân với $P^{-1}$ từ bên phải:

$$
D = {{ sh.D | tex }} \qquad A = P\,D\,P^{-1} = {{ sh.PD | tex }} {{ sh.Pinv | tex }} = {{ sh.A | tex }}
$$

Nếu biết $A$ và cần $D$, hãy nhân với $P^{-1}$ từ bên trái: $D = P^{-1} A P$.
{%- endif %} Khi không chắc mình cần công thức nào, hãy bắt đầu từ $AP = PD$.

## Ánh xạ của bạn trên lưới riêng của nó

{% if own_same_cell -%}
![Ánh xạ của bạn đưa $u$ tới $v$ và $v$ tới $u$, nên ô lưới được đưa tới chính chỗ của nó: ô tím phủ lên ô nét đứt, $Au$ nằm trên $v$ mờ, và $Av$ nằm trên $u$ mờ. Điểm rỗng là $q$, và điểm đặc là chỗ nó được đưa tới.](figure:own_before_after)
{%- else -%}
![Nét đứt và mờ: một ô của lưới, $u$ và $v$ trước khi áp dụng ánh xạ. Tím, xanh dương và cam: chỗ chúng được đưa tới. Điểm rỗng là $q$, và điểm đặc là chỗ nó được đưa tới.](figure:own_before_after)
{%- endif %}

{% if sh.kind == "stretch" -%}
Nhìn bốn con số của $A$ thì không thấy, nhưng ánh xạ của bạn chỉ là một **phép kéo giãn (stretch)**: {% if sh.D[0][0] == 1 %}dọc theo $u$ không có gì thay đổi{% else %}dọc theo $u$ mọi thứ được nhân với ${{ sh.D[0][0] }}${% endif %}, và {% if sh.D[1][1] == 1 %}dọc theo $v$ không có gì thay đổi{% else %}dọc theo $v$ mọi thứ được nhân với ${{ sh.D[1][1] }}${% endif %}.
{%- elif sh.kind == "shear" -%}
Nhìn bốn con số của $A$ thì không thấy, nhưng ánh xạ của bạn là một **phép trượt (shear)**: {% if sh.D[0][1] != 0 %}$u$ đứng yên, còn $v$ trượt dọc theo hướng của $u${% else %}$v$ đứng yên, còn $u$ trượt dọc theo hướng của $v${% endif %}.
{%- else -%}
Nhìn bốn con số của $A$ thì không thấy, nhưng ánh xạ của bạn làm hai hướng **đổi chỗ cho nhau**: $u$ được đưa tới một bội của $v$, và $v$ được đưa tới một bội của $u$.
{%- endif %}

Trên lưới đó, điểm $q = {{ sh.x_recipe }}$ cũng dễ theo dõi:

$$
D {{ sh.c | tex }} = {{ sh.Dc | tex }}
$$

{% if fwd -%}
Đây là toạ độ mà đề bài hỏi. Theo toạ độ thông thường, cùng điểm đó là ${{ sh.land_recipe }} = ({{ sh.land | join(", ") }})$, tức là $Aq$.
{%- else -%}
Đây là toạ độ trên lưới. Đề bài hỏi cùng điểm đó theo toạ độ thông thường: ${{ sh.land_recipe }} = ({{ sh.land | join(", ") }})$, tức là $Aq$.
{%- endif %}

## Tìm một cơ sở như vậy ở đâu

Có khi chính bài toán gợi ý nó: màu xám và hai hướng màu cho một điểm ảnh, các trục của máy ảnh cho một chuyển động. Ở đây nó được cho sẵn. Trong hình mở đầu, ánh xạ chỉ kéo giãn dọc theo $u$ và dọc theo $v$. Những hướng như vậy được gọi là **vectơ riêng (eigenvector)**, và một khối sau của lộ trình này sẽ chỉ cách tìm chúng từ ma trận.
