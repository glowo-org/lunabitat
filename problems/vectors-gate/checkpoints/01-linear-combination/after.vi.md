## Kết quả cho thấy điều gì

![Mặt phẳng chứa tam giác của bạn, trải phẳng trên trang, cùng lưới ô mà hai cạnh vẽ ra. Từ $A$: ${{ s_tex }}$ lần dọc theo $B - A$ (xanh lam), rồi ${{ t_tex }}$ lần dọc theo $C - A$ (cam), tới $P$.](figure:combination_walk)

{% if mode == "forward" -%}
Từ $A$, bạn đã đi ${{ s_tex }}$ lần{% if s[0] < 0 %} (đi lùi, vì số này âm){% endif %} dọc theo cạnh $B - A = ({{ show.e1 | join(', ') }})$ và ${{ t_tex }}$ lần{% if t[0] < 0 %} (đi lùi, vì số này âm){% endif %} dọc theo cạnh $C - A = ({{ show.e2 | join(', ') }})$. Bạn tới điểm $P = ({{ P_tex | join(', ') }})$.

Vậy hai con số này là một địa chỉ của $P$ trong mặt phẳng chứa tam giác. Chúng cho biết $P$ ở đâu, rõ ràng không kém ba toạ độ của nó.

Một lượt làm bài khác có thể hỏi theo chiều ngược lại: cho $P$, và bạn tìm $s$ và $t$.
{%- else -%}
$s = {{ s_tex }}$ và $t = {{ t_tex }}$: từ $A$, đi đúng chừng ấy lần dọc theo cạnh $B - A = ({{ show.e1 | join(', ') }})$ và dọc theo cạnh $C - A = ({{ show.e2 | join(', ') }})$, bạn tới $P$.

Hai trong ba phương trình toạ độ là đủ để tìm hai con số, và phương trình thứ ba cũng khớp. Chính sự khớp đó là ý nghĩa của câu "$P$ nằm trong mặt phẳng". Với một điểm nằm ngoài mặt phẳng, không có cặp $s$, $t$ nào thoả cả ba phương trình.

Một lượt làm bài khác có thể hỏi theo chiều ngược lại: cho $s$ và $t$, và bạn tìm $P$.
{%- endif %}

Có hai lỗi hay gặp ở đây. Lỗi thứ nhất là nhầm hai con số: $s$ đi với $B - A$, còn $t$ đi với $C - A$. Lỗi thứ hai là xuất phát từ gốc toạ độ: đường đi bắt đầu ở $A$, nên hãy trừ $A$ đi trước khi tổ hợp, rồi cộng lại sau.

Nếu checkpoint này khó hơn mức đáng lẽ, bài luyện tập dành cho nó là *Mixing Two Colours*.

## Tiếp theo

Vẫn tam giác đó, và một trong các góc của nó.
