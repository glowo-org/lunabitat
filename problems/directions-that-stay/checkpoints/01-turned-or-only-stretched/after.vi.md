{%- set k = sh.kept -%}
{%- set t = sh.turned -%}
## Một mũi tên vẫn nằm trên đường thẳng của nó

$$
A{{ k }} = {{ sh.kept_image | tex }} = {{ sh.lam }}\,{{ sh.kept_vec | tex }} \qquad\qquad A{{ t }} = {{ sh.turned_image | tex }}
$$

![Mờ: hai mũi tên của bạn trước phép biến dạng. $A{{ k }}$ nằm trên đường nét đứt của ${{ k }}${% if sh.lam_negative %}, ở phía bên kia gốc toạ độ{% endif %}. $A{{ t }}$ đã rời khỏi đường thẳng của ${{ t }}$: cung tròn xám cho thấy nó bị quay đi thế nào.](figure:one_stays)

Vậy ${{ k }}$ là một vectơ riêng (eigenvector) của $A$, với trị riêng (eigenvalue) ${{ sh.lam }}$. {% if sh.lam_negative %}Trị riêng này âm: $A{{ k }}$ dài gấp {{ sh.size }} lần ${{ k }}$ và chỉ theo chiều ngược lại. Đường thẳng vẫn là một, nên hướng được giữ nguyên.{% else %}$A{{ k }}$ dài gấp {{ sh.size }} lần ${{ k }}$, trên cùng một đường thẳng.{% endif %}

Mũi tên còn lại cho thấy cách kiểm tra. Phần tử thứ nhất của ${{ t }}$ được nhân với ${{ sh.ratios[0] }}$, còn phần tử thứ hai được nhân với ${{ sh.ratios[1] }}$. Đó là hai số khác nhau, nên $A{{ t }}$ không phải là bội của ${{ t }}$. Chỉ nhìn một phần tử thì không bao giờ kết luận được: mũi tên chỉ giữ nguyên hướng khi **cả hai** phần tử được nhân với cùng một số.

Với bộ theo dõi (tracker), điều này có nghĩa là: một cạnh (edge) chạy dọc theo ${{ k }}$ ở khung hình thứ nhất thì ở khung hình thứ hai cũng chạy dọc theo ${{ k }}$. Một cạnh chạy dọc theo ${{ t }}$ thì không.

## Cả đường thẳng được giữ nguyên

Lấy một bội $c\,{{ k }}$ bất kỳ của vectơ riêng của bạn. Ánh xạ (map) là tuyến tính, nên

$$
A\,(c\,{{ k }}) = c\,A{{ k }} = {{ sh.lam }}\,(c\,{{ k }})
$$

Mọi mũi tên trên đường thẳng của ${{ k }}$ đều được nhân với cùng số ${{ sh.lam }}$. Vậy một trị riêng không thuộc về riêng một mũi tên. Nó thuộc về cả một đường thẳng đi qua gốc toạ độ, và mọi mũi tên trên đường thẳng đó, trừ vectơ không, đều là vectơ riêng, không kém gì mũi tên của bạn.

## Tiếp theo

Lần này ${{ k }}$ được cho sẵn, và chỉ cần một phép nhân là kiểm tra được nó. Nhưng không ai kiểm tra được mọi mũi tên của mặt phẳng. Bước tiếp theo tìm các trị riêng trước, từ bốn con số của $A$.
