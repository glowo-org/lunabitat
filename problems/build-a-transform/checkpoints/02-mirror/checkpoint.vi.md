---
title: Một phép đối xứng
label_M: "Ma trận $M$ của phép đối xứng qua đường thẳng đi qua gốc toạ độ, {{ words.mirror_slope }} về bên phải và nghiêng ${{ mirror.deg }}^\circ$ so với trục $x$ khi bạn nhìn vào {{ words.mirror_medium }}, trong hệ toạ độ có $x$ hướng sang phải và $y$ {{ words.mirror_y }}: điền từng phần tử như khi bạn viết tay"
label_m: "Ảnh đối xứng của điểm $({{ mirror.point | join(', ') }})$: toạ độ $x$ ở ô trên, toạ độ $y$ ở ô dưới"
---
Lật một bức ảnh từ trái sang phải là cách rẻ nhất để nhân đôi một tập huấn luyện. Phép lật (flip) là một **phép đối xứng** (mirror, hay reflection): mỗi điểm nhảy thẳng qua một đường thẳng, tới chỗ nằm sau đường đó đúng bằng khoảng nó nằm trước. Các phép lật trong một quy trình huấn luyện lấy hai trục toạ độ làm trục đối xứng (mirror line). Ở đây trục đối xứng nằm nghiêng, và bạn vẫn hỏi như cũ: $e_1$ và $e_2$ đi đâu?

Phép đối xứng qua một trục đi qua gốc toạ độ không đổi độ dài, nên $e_1$ và $e_2$ lại rơi trên đường tròn đơn vị. Nó giữ nguyên góc giữa mũi tên và trục, chỉ đổi phía:

![Một mũi tên $v$ và ảnh đối xứng $v'$ của nó: cùng một góc với trục đối xứng màu tím, ở hai phía đối nhau.](figure:mirror_rule)

## Phép đối xứng của bạn

{% if mirror.frame == "paper" -%}
Một tờ giấy kẻ ô, với $x$ hướng sang phải và $y$ hướng **lên**.
{%- else -%}
Một bức ảnh trên màn hình, với $x$ hướng sang phải và $y$ hướng **xuống**, đúng như toạ độ điểm ảnh (pixel), và gốc toạ độ ở tâm bức ảnh.
{%- endif %}

Trục đối xứng đi qua gốc toạ độ. Khi bạn nhìn vào {{ words.mirror_medium }}, nó **{{ words.mirror_slope }} về bên phải**, nghiêng ${{ mirror.deg }}^\circ$ so với trục $x$.

![{% if mirror.frame == "paper" %}Tờ giấy{% else %}Màn hình{% endif %} của bạn, với $y$ {{ words.mirror_y }}. Bên trái: trục đối xứng, $e_1$ và $e_2$ trên đường tròn đơn vị. Bên phải: điểm $Q$.](figure:your_mirror)

## Nhiệm vụ

1. Viết ma trận $M$ của phép đối xứng này: ma trận mà $Mx$ là ảnh đối xứng của điểm $x$, với mọi $x$.
2. Ảnh đối xứng của điểm $Q = ({{ mirror.point | join(", ") }})$ là điểm nào?

## Cần nộp

- $M$, từng phần tử như khi bạn viết tay.
- Ảnh đối xứng của $Q$: toạ độ $x$ ở ô trên, toạ độ $y$ ở ô dưới.

Mọi phần tử đều có dạng chính xác, có $\sqrt{3}$ ở những chỗ cần.

<!-- hints -->
Mỗi mũi tên cơ sở tạo với trục đối xứng một góc bao nhiêu?

<!-- hint -->
Cũng góc đó ở phía bên kia: là chỗ nào trên đường tròn?

<!-- hint -->
Trên trang của bạn, $y$ ở chỗ đó dương hay âm?
<!-- /hints -->
