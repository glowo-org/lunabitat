---
title: Hai phép dời hình nối tiếp
label_R: "Khối quay $R$, ba hàng và ba cột, của phép dời hình duy nhất $M$ {% if chain.stated3 == 'words' %}dời một điểm trước tiên bằng ${{ chain.first3 }}$, sau đó bằng ${{ chain.last3 }}${% else %}làm công việc của hai dòng `Y = {{ chain.first3 }} @ X` và `Z = {{ chain.last3 }} @ Y`, sao cho `Z = M @ X`{% endif %}, với $A = {{ chain.A | tex }}$ và $B = {{ chain.B | tex }}$: điền từng phần tử như khi bạn viết ra giấy"
label_t: "Phần tịnh tiến $t$ của cùng ma trận $M$: ba phần tử của nó từ trên xuống dưới"
---
## Phép dời hình

Checkpoint 2 kết thúc với một ma trận gồm một khối quay $R$ và một cột $t$. Nó quay, rồi nó dịch: một điểm $q$ đi tới $Rq + t$. Không gì bị kéo giãn và không gì bị uốn cong, nên loại ánh xạ này được gọi là **phép dời hình** (rigid motion). Thị giác máy tính dùng phép dời hình để nói một camera hay một vật đang ở đâu, và chúng nằm trong không gian.

Trong không gian, ý tưởng vẫn như vậy; chỉ kích thước của các ma trận thay đổi. Bạn viết một điểm $X = (x, y, z)$ thành $(x, y, z, 1)$. Phép quay $R$ có ba hàng và ba cột, phần tịnh tiến $t$ có ba phần tử, và ma trận của phép dời hình có bốn hàng và bốn cột:

$$
\begin{bmatrix} R & t \\ 0 & 1 \end{bmatrix} \begin{bmatrix} X \\ 1 \end{bmatrix} = \begin{bmatrix} RX + t \\ 1 \end{bmatrix}
$$

Ma trận này được viết theo **khối** (blocks): $R$ thay cho chín phần tử, $t$ và $X$ mỗi cái thay cho ba, và số 0 thay cho một hàng ba số 0. Ví dụ, nếu $R$ là ma trận đơn vị và $t = (1, 2, 3)$, phép dời hình chỉ dịch: điểm $(4, 0, 0)$ đi tới $(5, 2, 3)$.

## Hai phép dời hình của bạn

$$
A = {{ chain.A | tex }} \qquad B = {{ chain.B | tex }}
$$

Gọi các khối của chúng là $R_A$, $t_A$ và $R_B$, $t_B$. Mỗi khối quay đưa mọi trục tới một trục, theo chiều thuận hoặc ngược: mỗi cột của nó là một vectơ cơ sở hoặc vectơ đối của một vectơ cơ sở.

![Mỗi phép dời hình làm gì với một tấm thẻ in chữ F (nét đứt: chỗ ban đầu). Nó xoay tấm thẻ quanh gốc toạ độ, rồi dịch tấm thẻ theo phần tịnh tiến của nó.](figure:two_motions)

{% if chain.stated3 == "words" -%}
Một điểm được dời **trước tiên bằng ${{ chain.first3 }}$**. Kết quả **sau đó được dời bằng ${{ chain.last3 }}$**.
{%- else -%}
Một chương trình dời một điểm trong hai dòng. `X` là điểm đó, viết thành một vectơ bốn phần tử kết thúc bằng số 1:

```python
Y = {{ chain.first3 }} @ X
Z = {{ chain.last3 }} @ Y
```

`@` là phép nhân của numpy giữa một ma trận với một vectơ, và giữa hai ma trận.
{%- endif %}

## Yêu cầu

{% if chain.stated3 == "words" -%}
Tìm ma trận duy nhất $M$ làm cả hai lần dời cùng lúc: $M$ nhân với $(x, y, z, 1)$ là nơi điểm $(x, y, z)$ có mặt ở cuối, kèm số 1 ở dưới.
{%- else -%}
Chương trình phải dời một triệu điểm, nên nó nên nhân hai ma trận một lần rồi áp kết quả lên mọi điểm. Tìm ma trận duy nhất $M$ sao cho `M @ X` cho ra `Z` của dòng thứ hai, với mọi điểm.
{%- endif %} $M$ lại là một phép dời hình, nên nó có dạng

$$
M = \begin{bmatrix} R & t \\ 0 & 1 \end{bmatrix}
$$

Hãy cho hai khối của nó.

## Cần nộp

- $R$, khối quay của $M$: ba hàng, mỗi hàng ba ô, điền từng phần tử như khi bạn viết ra giấy.
- $t$, phần tịnh tiến của $M$: ba phần tử của nó từ trên xuống dưới.

## Ghi chú

Khi đã biết $M$ là tích nào, bạn có thể nhân hai ma trận từng phần tử một: mười sáu tích vô hướng. Các khối giúp làm ngắn hơn. Hãy xem các hàng cuối, $(0, 0, 0, 1)$ ở cả hai ma trận, làm gì với tích.
