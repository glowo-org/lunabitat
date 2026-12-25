{%- set t = tr -%}
## Mỗi toạ độ được nhân với một số của riêng nó

$F$ có hai trị riêng (eigenvalue) là $1$ và ${{ t.d }}$. Với phần tử đầu bằng 1, các vectơ riêng (eigenvector) tương ứng là

$$
v_1 = \begin{bmatrix} 1 \\ 0 \end{bmatrix} \qquad v_2 = {{ t.v2 | tex }}
$$

Đặt chúng làm các cột của $V$. Khi đó $x_0 = Vc$, nên toạ độ là

$$
c = V^{-1} x_0 = {{ t.Vinv | tex }} {{ track.x0 | tex }} = {{ t.c | tex }}
$$

Một khung hình nhân $v_1$ với $1$ và nhân $v_2$ với ${{ t.d }}$. Khung hình kế tiếp lại làm đúng như vậy. Vậy sau {{ t.n }} khung hình:

$$
x_{ {{ t.n }} } = c_1 \cdot 1^{ {{ t.n }} }\, v_1 + c_2 \cdot {{ t.dn }}\, v_2 = {{ t.c[0] }} \begin{bmatrix} 1 \\ 0 \end{bmatrix} + {{ t.c2_br }} \cdot {{ t.dn_value }} {{ t.v2 | tex }} = {{ t.xn | tex }}
$$

Trong biểu mẫu, gõ `{{ t.xn_typed[0] }}` và `{{ t.xn_typed[1] }}` cũng cho kết quả đó.

![Các trạng thái của bạn, với vị trí tính sang phải và vận tốc tính lên trên. $x_0$ bằng $c_1 v_1$ (xanh dương) cộng $c_2 v_2$ (cam). Mỗi khung hình giữ nguyên phần xanh dương và nhân phần cam với ${{ t.d }}$, nên các trạng thái (chấm đen) đi dọc theo mũi tên cam, lùi về gốc của nó.](figure:split_state)

## Vật dừng lại ở đâu

Phần dọc theo $v_1$ có vận tốc 0 và không bao giờ thay đổi. Phần dọc theo $v_2$ mất dần, vì $\left({{ t.d }}\right)^n$ tiến về 0 khi $n$ tăng. Vậy chỉ còn lại $c_1 v_1 = ({{ t.rest }}, 0)$. Dự đoán chậm dần rồi dừng lại ở vị trí $c_1 = {{ t.rest }}$:

![Vị trí ở từng khung hình, cho tới khung hình {{ t.n }}. Mỗi bước (cam) bằng ${{ t.d }}$ lần bước trước đó. Đường xanh dương là chỗ vật dừng lại.](figure:coasting)

Vậy $c_1$ không chỉ là một toạ độ. Đó là chỗ mà bộ theo dõi (tracker) tiếp tục tìm vật, dù bộ phát hiện (detector) mất dấu vật bao lâu đi nữa.

## Không dùng tích vô hướng

Lỗi hay gặp ở đây là tính các toạ độ bằng tích vô hướng: $x_0 \cdot v_1 = {{ t.by_dot[0] }}$ và $x_0 \cdot v_2 = {{ t.by_dot[1] }}$. Cách đó chỉ đúng khi các vectơ cơ sở vuông góc với nhau và có độ dài 1. Các vectơ của bạn không vuông góc, vì $v_1 \cdot v_2 = 1$ chứ không phải 0. Vì vậy muốn có toạ độ thì cần $V^{-1}$.

## Tiếp theo

Bạn vừa đi theo một trạng thái. Tiếp theo, bạn tìm ma trận làm việc đó cho mọi trạng thái cùng lúc.
