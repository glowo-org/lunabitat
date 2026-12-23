---
title: Hai phép dời hình nối tiếp
label_R: "Khối quay $R$, ba hàng và ba cột, của phép dời hình duy nhất $M$ {% if chain.stated3 == 'words' %}dời một điểm trước tiên bằng ${{ chain.first3 }}$, sau đó bằng ${{ chain.last3 }}${% else %}làm công việc của hai dòng `Y = {{ chain.first3 }} @ X` và `Z = {{ chain.last3 }} @ Y`, sao cho `Z = M @ X`{% endif %}, với $A = {{ chain.A | tex }}$ và $B = {{ chain.B | tex }}$: điền từng phần tử như khi bạn viết ra giấy"
label_t: "Phần tịnh tiến $t$ của cùng ma trận $M$: ba phần tử của nó từ trên xuống dưới"
---
Ma trận của checkpoint 2 quay, rồi dịch: một điểm $q$ đi tới $Rq + t$, trong đó $R$ là khối quay và $t$ là cột cuối của nó. Ánh xạ như vậy được gọi là **[phép dời hình (rigid motion)](concept:rigid-transform)**, và thị giác máy tính dùng nó để nói một camera hay một vật đang ở đâu trong không gian. Hai phép dời hình nối tiếp nhau lại là một phép dời hình, và ở đây bạn đi tìm nó.

Trong không gian, một điểm $X = (x, y, z)$ được viết thành $(x, y, z, 1)$, và ma trận của phép dời hình có bốn hàng và bốn cột. Viết theo khối, $R$ thay cho chín phần tử, $t$ và $X$ mỗi cái thay cho ba, và số 0 thay cho một hàng ba số 0:

$$
\begin{bmatrix} R & t \\ 0 & 1 \end{bmatrix} \begin{bmatrix} X \\ 1 \end{bmatrix} = \begin{bmatrix} RX + t \\ 1 \end{bmatrix}
$$

## Hai phép dời hình của bạn

$$
A = {{ chain.A | tex }} \qquad B = {{ chain.B | tex }}
$$

Gọi các khối của chúng là $R_A$, $t_A$ và $R_B$, $t_B$.

![Mỗi phép dời hình làm gì với một tấm thẻ in chữ F (nét đứt: chỗ ban đầu). Nó quay tấm thẻ quanh gốc toạ độ, rồi dịch tấm thẻ theo phần tịnh tiến của nó.](figure:two_motions)

{% if chain.stated3 == "words" -%}
Một điểm được dời **trước tiên bằng ${{ chain.first3 }}$**. Kết quả **sau đó được dời bằng ${{ chain.last3 }}$**.
{%- else -%}
Một chương trình dời một điểm trong hai dòng. `X` là điểm đó, viết thành một vectơ bốn phần tử kết thúc bằng số 1, và `@` là phép nhân ma trận của numpy:

```python
Y = {{ chain.first3 }} @ X
Z = {{ chain.last3 }} @ Y
```
{%- endif %}

## Yêu cầu

{% if chain.stated3 == "words" -%}
Tìm ma trận duy nhất $M$ làm cả hai lần dời cùng lúc: $M$ nhân với $(x, y, z, 1)$ là vị trí cuối cùng của điểm $(x, y, z)$, kèm số 1 ở dưới.
{%- else -%}
Chương trình phải dời một triệu điểm, nên chỉ nên nhân hai ma trận một lần. Tìm ma trận duy nhất $M$ sao cho `M @ X` cho ra `Z` của dòng thứ hai, với mọi điểm.
{%- endif %} $M$ lại là một phép dời hình: hãy tìm hai khối của nó.

## Cần nộp

- $R$, khối quay của $M$: ba hàng, mỗi hàng ba ô, điền từng phần tử như khi bạn viết ra giấy.
- $t$, phần tịnh tiến của $M$: ba phần tử của nó từ trên xuống dưới.

<!-- hints -->
Tính mười sáu tích vô hướng cũng được, nhưng bạn có thể làm ít hơn. Viết theo khối, mỗi ma trận đưa một điểm $X$ tới $RX + t$, còn hàng cuối $(0, 0, 0, 1)$ chỉ giữ lại số 1. Sau cả hai phép dời hình, $X$ ở đâu?

<!-- hint -->
Đặt cả kết quả của phép dời hình tác động trước vào chỗ của $X$ trong phép còn lại. Rồi xếp các số hạng: thứ nhân với $X$ là khối $R$ của bạn, phần còn lại là $t$.
<!-- /hints -->
