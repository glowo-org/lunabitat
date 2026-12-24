{% set s = show.second -%}
## Vô nghiệm, hoặc cả một đường thẳng nghiệm

{% if case == "landings" -%}
Hàng 2 của $H$ bằng ${{ s.ratio }}$ lần hàng 1, nên $H$ có **hạng** (rank) 1, và $F$ đưa điểm nào cũng tới $h$ cộng một bội của $({{ s.u | join(", ") }})$. Cả ảnh nguồn rơi vào một đường thẳng của ảnh đầu ra, vì ba điểm rơi của các cặp điểm khớp đều nằm trên đường thẳng đó. Một điểm ngoài đường này không có điểm nguồn nào, còn một điểm trên đường này có cả một đường thẳng điểm nguồn.

![$F$ đưa mọi điểm vào đường màu tím. Đường xanh lục gồm các điểm nguồn mà $F$ đưa tới điểm xanh lục{% if s.rank == 1 %}, đường màu cam gồm các điểm mà nó đưa tới $P${% else %}. Không điểm nguồn nào được đưa tới $P$ (vòng tròn rỗng){% endif %}.](figure:flat_estimate)

{% if s.rank == 1 -%}
**$P$ của bạn nằm trên đường thẳng đó.** Cột thứ ba của $M$, $h - P = ({{ s.last | join(", ") }})$, là một bội của $({{ s.u | join(", ") }})$, như hai cột kia. Vì vậy $M$ có hạng 1, và một cơ sở của **không gian null** (null space) của nó có $3 - 1 = 2$ vectơ, chẳng hạn

$$
({{ s.kernel[0] | join(", ") }}) \qquad \left({{ s.kernel[1] | join(", ") }}\right)
$$

Vectơ thứ nhất có $w = 0$: nó là một hướng trong ảnh nguồn, và đi dọc theo hướng đó thì $F$ không đổi. Vectơ thứ hai có $w = 1$: nó là một điểm nguồn rơi vào $P$.
{%- else -%}
**$P$ của bạn nằm ngoài đường thẳng đó.** Cột thứ ba của $M$, $h - P = ({{ s.last | join(", ") }})$, không phải là bội của $({{ s.u | join(", ") }})$. Vì vậy $M$ có hạng 2, và một cơ sở của **không gian null** (null space) của nó có $3 - 2 = 1$ vectơ, chẳng hạn $({{ s.kernel[0] | join(", ") }})$. Vectơ này có $w = 0$: nó là một hướng trong ảnh nguồn, và đi dọc theo hướng đó thì $F$ không đổi. Nó không phải là một điểm nguồn rơi vào $P$.
{%- endif %}

**{{ "Cột" if second.line == "column" else "Hàng" }} ${{ "x" if second.line == "column" else "y" }} = {{ second.at }}$** cắt đường thẳng đó tại $({{ s.reached | join(", ") }})$. Với các điểm nguồn được đưa tới đây, cả hai hàng của $H z = ({{ s.reached | join(", ") }}) - h$ đều nói cùng một điều: ${{ s.equation }}$. Một nghiệm là đáp án của bạn, và các nghiệm khác nằm dọc theo hướng mà $H$ đưa về 0:

$$
z = \left({{ s.member | join(", ") }}\right) + \lambda\,({{ s.null | join(", ") }})
$$

{% if s.rank == 1 -%}
Lỗi hay gặp ở đây là dừng lại ở một vectơ cơ sở, tức hướng $({{ s.kernel[0] | join(", ") }})$. Chỉ nhìn hướng đó thì chưa biết có điểm nguồn nào rơi vào $P$ hay không.
{%- else -%}
Lỗi hay gặp ở đây là đếm theo hạng của $H$, rồi đi tìm $3 - 1 = 2$ vectơ. Không gian null ở đây là của $M$, và cột thứ ba của $M$ đã nâng hạng lên 2.
{%- endif %}
{%- else -%}
Ba điểm nguồn nằm trên một đường thẳng, ${{ s.line }}$. Vì vậy $K$ chỉ có **hạng** (rank) 2, và một cơ sở của **không gian null** (null space) của nó có $3 - 2 = 1$ vectơ, chẳng hạn ba con số của đường thẳng đó:

$$
n = ({{ s.null | join(", ") }})
$$

![Ba điểm nguồn và $Q$ đều nằm trên đường thẳng xanh lục ${{ s.line }}$.](figure:points_on_line)

Khi $K$ suy biến (singular), hệ hoặc vô nghiệm, hoặc có cả một đường thẳng nghiệm. Hệ của bạn có cả một đường thẳng nghiệm: phép khử biến vế phải thành $\left({{ s.z | join(", ") }}\right)$, nên hàng toàn số 0 trở thành $0 = 0$. Một nghiệm là nghiệm có ${{ second.pin }} = 0$, và các nghiệm khác hơn kém nó một bội của $n$:

$$
r = \left({{ s.member | join(", ") }}\right) + \lambda\,n
$$

$Q$ nằm trên đường thẳng của ba điểm, nên $n \cdot ({{ second.Q | join(", ") }}, 1) = 0$, và $\lambda\,n$ không thêm gì vào $x'$ của nó. Nghiệm nào cũng cho $Q$ giá trị $x' = {{ s.k }}$. Còn tại một điểm ngoài đường thẳng, mỗi nghiệm cho một giá trị khác: ba cặp điểm khớp nằm trên một đường thẳng không nói gì về phần còn lại của bức ảnh.

Lỗi hay gặp ở đây là tính cả nghiệm có ${{ second.pin }} = 0$ là vectơ cơ sở thứ hai. $K$ đưa nó tới vế phải chứ không đưa về 0, nên nó không thuộc không gian null.
{%- endif %}

Nếu checkpoint này khó hơn mức đáng lẽ, bài luyện tập dành cho nó là *None, One or a Line of Them*.

## Đã xong khối này

Khi bài kiểm tra này được chấp nhận, bạn đã hoàn thành khối *Linear systems, inverses and determinants*.

Khối tiếp theo là *Bases, change of basis and orthogonality*, bắt đầu với bài *A Grid of Your Own*. Trong bài đó, $A z + t$ của bài kiểm tra này mang một ý nghĩa khác: $z$ là một địa chỉ trên một lưới nghiêng, các cột của $A$ là các bước đi trên lưới, còn $t$ là điểm xuất phát của lưới.
