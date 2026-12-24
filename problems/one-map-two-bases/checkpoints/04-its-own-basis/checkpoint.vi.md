---
title: Một ánh xạ trong cơ sở của chính nó
label_M: "{% if own.mode == 'forward' %}Ma trận $D$ của ánh xạ trong cơ sở $u = ({{ own.u | join(', ') }})$, $v = ({{ own.v | join(', ') }})$, với ánh xạ có ma trận thông thường $A = {{ own.A | tex }}${% else %}Ma trận thông thường $A$ của ánh xạ đưa $u = ({{ own.u | join(', ') }})$ tới ${{ own.lands[0] }}$ và $v = ({{ own.v | join(', ') }})$ tới ${{ own.lands[1] }}${% endif %}: từng phần tử như bạn viết trên giấy"
label_w: "{% if own.mode == 'forward' %}Toạ độ $(u, v)$ của điểm mà $q = ({{ own.x | join(', ') }})$ được đưa tới: toạ độ theo $u$ ở ô trên, toạ độ theo $v$ ở ô dưới{% else %}Điểm mà $q = {{ own.show.x_recipe }}$ được đưa tới, theo toạ độ thông thường: toạ độ $x$ của nó ở ô trên, toạ độ $y$ của nó ở ô dưới{% endif %}"
---
Các cột của một ma trận là những chỗ mà $e_1$ và $e_2$ được đưa tới (*Where the Basis Lands*). Điều đó đúng trong mọi cơ sở (basis).

Lấy một cơ sở $u$, $v$ của mặt phẳng. **Ma trận của một ánh xạ trong cơ sở $(u, v)$** có hai cột: chỗ $u$ được đưa tới và chỗ $v$ được đưa tới, cả hai viết theo toạ độ $(u, v)$. Ma trận này nhận toạ độ $(u, v)$ của một điểm, và cho ra toạ độ $(u, v)$ của chỗ mà điểm đó được đưa tới.

Trong hình mở đầu, $u$ được đưa tới $1\,u + 0\,v$ và $v$ được đưa tới $0\,u + 4\,v$. Vậy các cột ở đó là $(1, 0)$ và $(0, 4)$.

{% if own.mode == "forward" -%}
## Ánh xạ của bạn

Trên giấy kẻ ô vuông, một ánh xạ của mặt phẳng có ma trận

$$
A = {{ own.A | tex }}
$$

Nó dễ hiểu hơn trong cơ sở

$$
u = {{ own.u | tex }} \qquad v = {{ own.v | tex }}
$$

![Cơ sở $u$, $v$ của bạn và một ô, được tô màu, của lưới mà nó tạo ra. Ô đó và điểm $q$ được vẽ ở vị trí trước khi áp dụng ánh xạ.](figure:your_basis)

## Nhiệm vụ

1. Viết ma trận $D$ của ánh xạ của bạn trong cơ sở $(u, v)$.
2. Điểm $q = ({{ own.x | join(", ") }})$ được cho theo toạ độ thông thường. Tìm toạ độ $(u, v)$ của điểm mà ánh xạ đưa nó tới.

## Cần nộp

- $D$, từng phần tử như bạn viết trên giấy: hai hàng, mỗi hàng hai ô.
- Điểm mà $q$ được đưa tới, theo toạ độ $(u, v)$: toạ độ theo $u$ ở ô trên, toạ độ theo $v$ ở ô dưới.

## Ghi chú

Bạn có thể thử lại $D$ bằng một phép nhân. Cột thứ nhất của nó cho biết $u$ được đưa tới đâu, viết thành một tổ hợp của $u$ và $v$. Hãy tính $Au$ rồi so sánh.
{%- else -%}
## Ánh xạ của bạn

Một ánh xạ của mặt phẳng được mô tả trên một lưới riêng của nó. Lưới đó do cơ sở sau tạo ra:

$$
u = {{ own.u | tex }} \qquad v = {{ own.v | tex }}
$$

và ánh xạ đưa

$$
u \ \longmapsto\ {{ own.lands[0] }} \qquad\qquad v \ \longmapsto\ {{ own.lands[1] }}
$$

![Cơ sở của bạn và lưới mà nó tạo ra, với một ô được tô màu. Ô đó và điểm $q$ được vẽ ở vị trí trước khi áp dụng ánh xạ.](figure:your_basis)

Chương trình lưu các điểm theo toạ độ thông thường. Vì vậy nó cần ma trận thông thường: ma trận $A$ sao cho $Ax$ là điểm mà $x$ được đưa tới, cả hai viết theo toạ độ thông thường.

## Nhiệm vụ

1. Viết ma trận thông thường $A$ của ánh xạ của bạn.
2. Điểm $q$ được cho trên lưới: $q = {{ own.show.x_recipe }}$, nên toạ độ $(u, v)$ của nó là $({{ own.c | join(", ") }})$. Tìm điểm mà ánh xạ đưa nó tới, theo toạ độ thông thường.

## Cần nộp

- $A$, từng phần tử như bạn viết trên giấy: hai hàng, mỗi hàng hai ô.
- Điểm mà $q$ được đưa tới, theo toạ độ thông thường: toạ độ $x$ ở ô trên, toạ độ $y$ ở ô dưới.

## Ghi chú

Hãy bắt đầu từ ma trận của ánh xạ trong cơ sở $(u, v)$: các cột của nó cho biết $u$ và $v$ được đưa tới đâu. Và bạn có thể thử lại $A$ bằng một phép nhân: $Au$ phải là điểm mà $u$ được đưa tới.
{%- endif %}
