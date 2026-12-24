---
title: Đọc một ma trận
label_scale_A: "Hệ số mà $A = {{ read.A | tex }}$ nhân vào mọi độ dài"
label_angle_A: "Góc mà $A$ quay mặt phẳng, tính bằng độ, từ $-180$ đến $180$, dương nếu phép quay đi {{ words.read_sense }} khi bạn nhìn vào {{ words.read_medium }} ($x$ hướng sang phải, $y$ {{ words.read_y }})"
label_scale_B: "Hệ số mà $B = {{ read.B | tex }}$ nhân vào mọi độ dài"
label_angle_B: "Góc mà $B$ quay mặt phẳng, tính bằng độ, từ $-180$ đến $180$, dương nếu phép quay đi {{ words.read_sense }} khi bạn nhìn vào {{ words.read_medium }}"
---
Một bộ theo dõi (tracker) ghép cặp vài điểm trên một vật giữa hai khung hình của một đoạn video, rồi tìm một phép quay, một phép co giãn (scale) và một phép tịnh tiến (shift) khớp với cách các điểm đó di chuyển. Hàm `cv2.estimateAffinePartial2D` của OpenCV làm việc này. Bỏ phần tịnh tiến đi, thứ nó trả về là một ma trận có dạng:

$$
\begin{bmatrix} a & -b \\ b & a \end{bmatrix}
$$

Dù $a$ và $b$ là bao nhiêu (miễn là không cùng bằng 0), một ma trận như vậy làm hai việc cùng lúc. Nó **quay** mặt phẳng quanh gốc toạ độ một góc nào đó, và nó **co giãn** mặt phẳng: mọi độ dài được nhân với cùng một hệ số dương. Bộ theo dõi cần chính góc đó và hệ số đó. Nhìn bốn con số thì chưa thấy ngay, nhưng cả hai nằm trong các cột của ma trận.

## Các ma trận của bạn

$$
A = {{ read.A | tex }} \qquad B = {{ read.B | tex }}
$$

{% if read.frame == "paper" -%}
Cả hai tác động lên toạ độ của giấy kẻ ô, với $x$ hướng sang phải và $y$ hướng **lên**.
{%- else -%}
Cả hai tác động lên toạ độ điểm ảnh (pixel), với $x$ hướng sang phải và $y$ hướng **xuống**.
{%- endif %}

![Các cột của $A$ và của $B$ vẽ thành mũi tên, với $y$ {{ words.read_y }}. Bên phải: chiều mà trang này coi là dương.](figure:your_matrices)

## Nhiệm vụ

Với mỗi ma trận, hãy tìm

1. **hệ số co giãn** (scale) của nó: hệ số mà nó nhân vào mọi độ dài;
2. **góc** của nó: nó quay mặt phẳng bao nhiêu độ, trong khoảng từ $-180^\circ$ đến $180^\circ$. Phép quay được tính là **dương nếu nó đi {{ words.read_sense }}** khi bạn nhìn vào {{ words.read_medium }}, và là âm nếu nó đi {{ words.read_other_sense }}.

## Cần nộp

Bốn con số: hệ số co giãn và góc của $A$, rồi hệ số co giãn và góc của $B$.

Các hệ số co giãn có dạng chính xác. Các góc không phải số tròn: hãy gõ mỗi góc dưới dạng một biểu thức chính xác, hoặc một số thập phân có ít nhất ba chữ số sau dấu chấm.

<!-- hints -->
$e_1$ trước và sau: những gì đã thay đổi?

<!-- hint -->
Các mũi tên xanh lam trong hình: góc của bạn có khớp với chúng không?

<!-- hint -->
Trên trang của bạn, quay theo chiều nào là dương?
<!-- /hints -->
