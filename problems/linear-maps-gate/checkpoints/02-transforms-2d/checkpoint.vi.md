---
title: "Các phép biến đổi mặt phẳng: bước thứ hai"
label_B: "Ma trận $B$ của {% if kind == 'turn' %}phép quay quanh gốc toạ độ một góc ${{ deg }}^\circ$ mà bạn thấy đi {{ words.sense }} trên màn hình{% elif kind == 'mirror' %}phép đối xứng qua đường thẳng đi qua gốc toạ độ, nghiêng ${{ deg }}^\circ$ so với trục $x$, mà bạn thấy chạy từ {{ words.runs }} trên màn hình{% elif axis == 'x' %}phép trượt dọc trục $x$ làm điểm mà bạn thấy ở phía trên gốc toạ độ ${{ dist }}$ đơn vị trên màn hình trượt ${{ slide }}$ đơn vị sang {{ words.toward }}{% else %}phép trượt dọc trục $y$ làm điểm ở bên phải gốc toạ độ ${{ dist }}$ đơn vị trượt ${{ slide }}$ đơn vị, {{ words.toward }} khi bạn nhìn trên màn hình{% endif %}, trong hệ toạ độ có $x$ hướng sang phải và $y$ hướng xuống: điền từng phần tử như khi bạn viết trên giấy"
---
Bước thứ hai của quy trình, $B$, cũng là một ánh xạ tuyến tính của mặt phẳng. Lần này nó được cho bằng lời, và lời mô tả chỉ nói về riêng bước này.

Trên màn hình, $x$ hướng sang phải và $y$ hướng **xuống**. Mọi hướng trong lời mô tả đều là hướng bạn thấy khi nhìn vào màn hình.

{% if kind == "turn" -%}
$B$ quay mặt phẳng quanh gốc toạ độ một góc ${{ deg }}^\circ$. Bạn thấy nó quay **{{ words.sense }}**.

![Mũi tên xám cho biết phép quay đi theo chiều nào, chứ không cho biết quay bao nhiêu.](figure:the_step)
{%- elif kind == "mirror" -%}
$B$ là phép đối xứng (mirror) qua một đường thẳng đi qua gốc toạ độ. Đường thẳng này tạo với trục $x$ một góc ${{ deg }}^\circ$, và bạn thấy nó chạy **từ {{ words.runs }}**.

![Trục đối xứng trên màn hình của bạn.](figure:the_step)
{%- elif axis == "x" -%}
$B$ là một phép trượt (shear) dọc trục $x$: các điểm trên trục $x$ đứng yên, còn mọi điểm khác trượt song song với trục đó.

Điểm mà bạn thấy ở ngay **phía trên** gốc toạ độ, cách gốc ${{ dist }}$ đơn vị, trượt ${{ slide }}$ đơn vị sang **{{ words.toward }}**.

![Trục $x$ (nét đậm) đứng yên. Điểm xanh lục trượt đi.](figure:the_step)
{%- else -%}
$B$ là một phép trượt (shear) dọc trục $y$: các điểm trên trục $y$ đứng yên, còn mọi điểm khác trượt song song với trục đó.

Điểm ở **bên phải** gốc toạ độ, cách gốc ${{ dist }}$ đơn vị, trượt ${{ slide }}$ đơn vị, và bạn thấy nó đi **{{ words.toward }}**.

![Trục $y$ (nét đậm) đứng yên. Điểm xanh lục trượt đi.](figure:the_step)
{%- endif %}

## Cần nộp

Ma trận $B$ của bước này, điền từng phần tử như khi bạn viết trên giấy: bước này đưa điểm $x$, viết thành cột, tới $Bx$.
