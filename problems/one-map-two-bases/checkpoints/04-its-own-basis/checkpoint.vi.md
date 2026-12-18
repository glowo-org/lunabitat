---
title: Một ánh xạ trong cơ sở của chính nó
label_M: "{% if own.mode == 'forward' %}Ma trận $D$ của ánh xạ trong cơ sở $u = ({{ own.u | join(', ') }})$, $v = ({{ own.v | join(', ') }})$, với ánh xạ có ma trận thông thường $A = {{ own.A | tex }}${% else %}Ma trận thông thường $A$ của ánh xạ đưa $u = ({{ own.u | join(', ') }})$ tới ${{ own.lands[0] }}$ và $v = ({{ own.v | join(', ') }})$ tới ${{ own.lands[1] }}${% endif %}: từng phần tử như bạn viết trên giấy"
label_w: "{% if own.mode == 'forward' %}Toạ độ $(u, v)$ của điểm mà $q = ({{ own.x | join(', ') }})$ được đưa tới: toạ độ theo $u$ ở ô trên, toạ độ theo $v$ ở ô dưới{% else %}Điểm mà $q = {{ own.show.x_recipe }}$ được đưa tới, theo toạ độ thông thường: toạ độ $x$ của nó ở ô trên, toạ độ $y$ của nó ở ô dưới{% endif %}"
---
## Các cột của một ma trận, trong cơ sở bất kỳ

*Where the Basis Lands* đã cho bạn một câu để đọc một ma trận: các cột của nó là những chỗ mà $e_1$ và $e_2$ được đưa tới. Câu đó đúng trong mọi cơ sở.

Lấy một cơ sở $u$, $v$ của mặt phẳng. **Ma trận của một ánh xạ trong cơ sở $(u, v)$** có hai cột: chỗ $u$ được đưa tới và chỗ $v$ được đưa tới, cả hai viết theo toạ độ $(u, v)$. Ma trận này nhận toạ độ $(u, v)$ của một điểm và cho ra toạ độ $(u, v)$ của điểm mà nó được đưa tới.

Hãy nhìn lại ánh xạ của hình mở đầu:

![Ánh xạ của hình mở đầu, trên giấy kẻ ô vuông và trên giấy kẻ dọc theo $u = (1, 1)$ và $v = (-2, 1)$.](figure:two_grids)

Trên giấy kẻ ô vuông, ma trận của nó là $A$. Hãy áp $A$ lên hai vectơ cơ sở:

$$
A = \begin{bmatrix} 3 & -2 \\ -1 & 2 \end{bmatrix} \qquad A u = \begin{bmatrix} 1 \\ 1 \end{bmatrix} = u \qquad A v = \begin{bmatrix} -8 \\ 4 \end{bmatrix} = 4\,v
$$

Vậy $u$ được đưa tới $1\,u + 0\,v$, và $v$ được đưa tới $0\,u + 4\,v$. Các toạ độ này là các cột của ma trận của ánh xạ trong cơ sở $(u, v)$:

$$
D = \begin{bmatrix} 1 & 0 \\ 0 & 4 \end{bmatrix}
$$

Con đường của hai checkpoint trước cho cùng ma trận đó. Viết $u$ và $v$ thành các cột của $P$. Để áp ánh xạ lên toạ độ $(u, v)$, hãy chuyển chúng sang toạ độ thông thường bằng $P$, áp $A$, rồi chuyển về bằng $P^{-1}$:

$$
D = P^{-1} A\,P
$$

{% if own.mode == "forward" -%}
## Ánh xạ của bạn

Một ánh xạ của mặt phẳng, trên giấy kẻ ô vuông, có ma trận

$$
A = {{ own.A | tex }}
$$

Có người bảo bạn rằng nó dễ hiểu hơn trong cơ sở

$$
u = {{ own.u | tex }} \qquad v = {{ own.v | tex }}
$$

![Cơ sở $u$, $v$ của bạn và một ô của lưới mà nó vẽ ra, được tô màu. Ô đó và điểm $q$ được vẽ trước khi áp ánh xạ: chỗ chúng được đưa tới không được vẽ.](figure:your_basis)

## Nhiệm vụ

1. Viết ma trận $D$ của ánh xạ của bạn trong cơ sở $(u, v)$.
2. Điểm $q = ({{ own.x | join(", ") }})$ được cho theo toạ độ thông thường. Tìm toạ độ $(u, v)$ của điểm mà ánh xạ đưa nó tới.

## Cần nộp

- $D$, từng phần tử như bạn viết trên giấy: hai hàng, mỗi hàng hai ô.
- Điểm mà $q$ được đưa tới, theo toạ độ $(u, v)$: toạ độ theo $u$ ở ô trên, toạ độ theo $v$ ở ô dưới.

## Ghi chú

Bạn có thể thử $D$ của mình bằng một phép nhân. Cột thứ nhất của nó cho biết $u$ được đưa tới đâu, dưới dạng một tổ hợp của $u$ và $v$. Hãy tính $Au$ và so sánh.
{%- else -%}
## Ánh xạ của bạn

Một ánh xạ của mặt phẳng được mô tả trên một lưới riêng của nó. Lưới được vẽ bởi cơ sở

$$
u = {{ own.u | tex }} \qquad v = {{ own.v | tex }}
$$

và ánh xạ đưa

$$
u \ \longmapsto\ {{ own.lands[0] }} \qquad\qquad v \ \longmapsto\ {{ own.lands[1] }}
$$

![Cơ sở của bạn và lưới mà nó vẽ ra, với một ô được tô màu. Ô đó và điểm $q$ được vẽ trước khi áp ánh xạ: chỗ chúng được đưa tới không được vẽ.](figure:your_basis)

Một chương trình không dùng được ánh xạ ở dạng này. Nó giữ các điểm của nó theo toạ độ thông thường, nên nó cần ma trận thông thường: ma trận $A$ sao cho $Ax$ là điểm mà $x$ được đưa tới, cả hai viết theo toạ độ thông thường.

## Nhiệm vụ

1. Viết ma trận thông thường $A$ của ánh xạ của bạn.
2. Điểm $q$ được cho trên lưới: $q = {{ own.show.x_recipe }}$, nên toạ độ $(u, v)$ của nó là $({{ own.c | join(", ") }})$. Tìm điểm mà ánh xạ đưa nó tới, theo toạ độ thông thường.

## Cần nộp

- $A$, từng phần tử như bạn viết trên giấy: hai hàng, mỗi hàng hai ô.
- Điểm mà $q$ được đưa tới, theo toạ độ thông thường: toạ độ $x$ của nó ở ô trên, toạ độ $y$ của nó ở ô dưới.

## Ghi chú

Hãy bắt đầu với ma trận của ánh xạ trong cơ sở $(u, v)$. Bạn có thể đọc nó từ hai dòng $u \mapsto \dots$ và $v \mapsto \dots$: các hệ số của chúng là các cột của nó. Và bạn có thể thử $A$ của mình bằng một phép nhân: $Au$ phải là điểm mà $u$ được đưa tới.
{%- endif %}
