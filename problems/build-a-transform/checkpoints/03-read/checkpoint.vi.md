---
title: Đọc một ma trận
label_scale_A: "Hệ số mà $A = {{ read.A | tex }}$ nhân vào mọi độ dài"
label_angle_A: "Góc mà $A$ quay mặt phẳng, tính bằng độ, từ $-180$ đến $180$, dương nếu phép quay đi {{ words.read_sense }} khi bạn nhìn vào {{ words.read_medium }} ($x$ hướng sang phải, $y$ {{ words.read_y }})"
label_scale_B: "Hệ số mà $B = {{ read.B | tex }}$ nhân vào mọi độ dài"
label_angle_B: "Góc mà $B$ quay mặt phẳng, tính bằng độ, từ $-180$ đến $180$, dương nếu phép quay đi {{ words.read_sense }} khi bạn nhìn vào {{ words.read_medium }}"
---
Một bộ theo dõi (tracker) bám theo một vật qua một đoạn video. Giữa hai khung hình, nó ghép cặp vài điểm trên vật, rồi khớp (fit) một phép quay, một phép co giãn và một phép tịnh tiến với cách các điểm đó đã di chuyển. Hàm `cv2.estimateAffinePartial2D` của OpenCV làm việc này. Nó trả về sáu con số, và chỉ bốn trong số đó là tự do:

$$
\begin{bmatrix} a & -b & t_x \\ b & a & t_y \end{bmatrix}
$$

Cột thứ ba là một phép tịnh tiến (shift); một bài sau trong khối này sẽ nói về nó. Phần còn lại là một ma trận hai hàng hai cột:

$$
\begin{bmatrix} a & -b \\ b & a \end{bmatrix}
$$

Dù $a$ và $b$ là bao nhiêu (miễn là chúng không cùng bằng 0), một ma trận có dạng này làm hai việc cùng lúc. Nó **quay** mặt phẳng quanh gốc toạ độ một góc nào đó, và nó **co giãn** (scale) mặt phẳng: mọi độ dài được nhân với cùng một hệ số dương. Không gì bị lật, không gì bị làm nghiêng. Bộ theo dõi cần chính góc đó và hệ số đó: vật đã xoay bao nhiêu, và đã to lên bao nhiêu.

Ma trận không in chúng ra, nhưng các cột của nó chứa chúng.

## Các ma trận của bạn

Hai cặp khung hình cho ra hai ma trận sau:

$$
A = {{ read.A | tex }} \qquad B = {{ read.B | tex }}
$$

{% if read.frame == "paper" -%}
Cả hai tác động lên toạ độ của giấy kẻ ô, với $x$ hướng sang phải và $y$ hướng **lên**.
{%- else -%}
Cả hai tác động lên toạ độ điểm ảnh (pixel), với $x$ hướng sang phải và $y$ hướng **xuống**.
{%- endif %}

![Các cột của $A$ và của $B$ vẽ thành mũi tên, $y$ {{ words.read_y }}: $Ae_1$ là cột đầu của $A$, $Ae_2$ là cột thứ hai. Bên phải: chiều mà trang này coi là dương.](figure:your_matrices)

## Nhiệm vụ

Với mỗi ma trận trong hai ma trận, hãy tìm

1. **hệ số co giãn** (scale) của nó: hệ số mà nó nhân vào mọi độ dài;
2. **góc** của nó: nó quay mặt phẳng bao xa, tính bằng độ, trong khoảng từ $-180^\circ$ đến $180^\circ$. Một phép quay được tính là **dương nếu nó đi {{ words.read_sense }}** khi bạn nhìn vào {{ words.read_medium }}, và là âm nếu nó đi {{ words.read_other_sense }}.

## Cần nộp

Bốn con số: hệ số co giãn và góc của $A$, rồi hệ số co giãn và góc của $B$.

Các hệ số co giãn có dạng chính xác. Các góc không phải số tròn: hãy gõ mỗi góc dưới dạng một biểu thức chính xác hoặc một số thập phân.

## Ghi chú

Hãy hỏi mỗi ma trận câu quen thuộc: nó đưa $e_1$ đi đâu, và nó đưa $e_2$ đi đâu?
