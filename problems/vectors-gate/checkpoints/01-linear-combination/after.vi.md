## Một địa chỉ trong mặt phẳng

![Mặt phẳng chứa tam giác của bạn, trải phẳng trên trang, và đường đi từ $A$ tới $P$: trước hết dọc theo $B - A$ (xanh dương), rồi dọc theo $C - A$ (cam).](figure:combination_walk)

Bắt đầu từ $A$. Đi ${{ s_tex }}$ lần cạnh $B - A = ({{ show.e1 | join(', ') }})$, rồi ${{ t_tex }}$ lần cạnh $C - A = ({{ show.e2 | join(', ') }})$, và bạn tới $P = ({{ P_tex | join(', ') }})$.{% if s[0] < 0 or t[0] < 0 %} Số âm nghĩa là bạn đi ngược chiều mũi tên.{% endif %}

Vậy $s$ và $t$ là một địa chỉ của $P$ trong mặt phẳng chứa tam giác. Hai số ấy cho biết $P$ ở đâu, không kém gì ba toạ độ của nó.

{% if mode == "forward" -%}
Lỗi hay gặp ở đây là xuất phát từ gốc toạ độ. Hai cạnh chỉ cho biết từ $A$ phải đi tiếp thế nào, nên bạn phải cộng cả chính $A$ nữa.
{%- else -%}
Lỗi hay gặp ở đây là xuất phát từ gốc toạ độ. Đường đi dọc theo hai cạnh dẫn từ $A$ tới $P$, nên hãy lấy $P$ trừ $A$ trước khi tìm $s$ và $t$.
{%- endif %}

Nếu checkpoint này khó hơn mức đáng lẽ, bài luyện tập dành cho nó là *Mixing Two Colours*.

## Tiếp theo

Vẫn tam giác đó, và một trong các góc của nó.
