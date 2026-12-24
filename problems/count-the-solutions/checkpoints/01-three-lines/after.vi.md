## Hạng đếm số phương trình nói thêm điều mới

$$
R = {{ show.R | tex }}
$$

Số phần tử trụ (pivot) của $R$ là **hạng (rank)** của ma trận. Các phần tử trụ của bạn nằm ở cột {{ show.pivot_columns | replace(' and ', ' và ') }}, nên $A$ có hạng 2.{% if swap %} Đường thẳng thứ nhất của bạn không có $x$, nên trước tiên hai hàng phải đổi chỗ cho nhau.{% endif %}{% if mode == "parallel" %} Cột 2 không có phần tử trụ: khi hàng 1 khử cột 1, nó khử luôn cả cột 2.{% endif %}

Hàng cuối toàn số 0: một trong ba phương trình không nói thêm điều gì mới. Bạn có thể kiểm tra điều này ngay trên các đường thẳng, từng thành phần một:

$$
l_3 = {{ show.dependency }}
$$

Vậy khi $l_1 \cdot p = 0$ và $l_2 \cdot p = 0$ thì cũng có $l_3 \cdot p = 0$. Điểm nào đã thoả mãn hai phương trình đầu thì phương trình thứ ba không loại được nữa. Trong ba phương trình chỉ có hai phương trình **độc lập (independent)**, và đó là con số mà hạng đếm. Chỉ nhìn $A$ thì bạn không thấy được điều này.

## Vẫn các nghiệm đó, nhưng dễ đọc hơn

Hãy đọc hai hàng đầu của $R$ như hai đường thẳng, $r_1$ và $r_2$.

{% if mode == "meet" -%}
![Trái: ba đường thẳng của bạn. Phải: $r_1$ là một đường thẳng đứng, $r_2$ là một đường nằm ngang, và chúng cắt nhau đúng chỗ ba đường của bạn gặp nhau.](figure:reduced_lines)
{%- else -%}
![Trái: ba đường thẳng của bạn. Phải: $r_1$ là đường thẳng qua $(0, 0)$ chạy cùng hướng với các đường của bạn. Không điểm ảnh nào nằm trên $r_2 = (0, 0, 1)$, nên hình không vẽ nó.](figure:reduced_lines)
{%- endif %}

Một điểm nằm trên mọi đường cũ thì cũng nằm trên mọi đường mà một phép biến đổi hàng tạo ra từ chúng. Và mỗi phép biến đổi đều có một phép khác hoàn tác được nó, nên cũng không có điểm mới nào chen vào. {% if mode == "meet" -%}
Ba đường thẳng của bạn đã trở thành hai đường đơn giản hơn đi qua cùng một điểm.
{%- else -%}
Ba đường thẳng của bạn đã trở thành một đường thẳng và hàng $(0, 0, 1)$. Với $p = (x, y, w)$, hàng đó là phương trình $w = 0$, mà một điểm ảnh luôn kết thúc bằng 1: không điểm ảnh nào nằm trên cả ba đường.
{%- endif %}

## Tiếp theo

$R$ có cùng các nghiệm với $A$. Ở checkpoint tiếp theo, bạn đọc các nghiệm đó ra.
