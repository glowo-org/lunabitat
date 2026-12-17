## Hai phần tử trụ

$$
R = {{ show.R | tex }}
$$

Các phần tử trụ (pivot) nằm ở cột {{ show.pivot_columns | replace(' and ', ' và ') }}, và hàng cuối bằng 0.{% if swap %} Đường thẳng thứ nhất của bạn không có $x$, nên cột 1 không có phần tử trụ cho hàng 1, và hai hàng phải đổi chỗ cho nhau trước tiên.{% endif %}{% if mode == "parallel" %} Cột 2 không có phần tử trụ: khi hàng 1 khử cột 1, nó cũng khử luôn cột 2, và việc tìm kiếm chuyển sang cột 3.{% endif %}

Số phần tử trụ của $R$ là **hạng (rank)** của ma trận. Ma trận $A$ của bạn có hạng 2.

Hãy đọc các hàng của $R$ như những đường thẳng, giống như bạn đã đọc các hàng của $A$. Gọi hai hàng đầu là $r_1$ và $r_2$.

{% if mode == "meet" -%}
![Trái: ba đường thẳng của bạn. Phải: $r_1$ là một đường thẳng đứng và $r_2$ là một đường nằm ngang, và chúng cắt nhau đúng ở chỗ ba đường của bạn gặp nhau. Hàng thứ ba của $R$ bằng 0, nên nó không phải đường thẳng nào cả.](figure:reduced_lines)

Phép khử đã đổi ba đường thẳng của bạn lấy hai đường đơn giản hơn đi qua cùng một điểm, và đường thứ ba biến mất.
{%- else -%}
![Trái: ba đường thẳng của bạn. Phải: $r_1$ là đường thẳng qua $(0, 0)$ chạy cùng hướng với các đường của bạn. $r_2 = (0, 0, 1)$ nói rằng $1 = 0$ với mọi điểm ảnh, nên không điểm ảnh nào nằm trên nó. Hàng thứ ba của $R$ bằng 0.](figure:reduced_lines)

Phép khử đã đổi ba đường thẳng của bạn lấy một đường thẳng và hàng $(0, 0, 1)$. Hàng đó là phương trình $w = 0$ với $p = (x, y, w)$. Không điểm ảnh nào có $w = 0$, vì một điểm ảnh luôn kết thúc bằng 1. Hãy nhớ điều này cho checkpoint tiếp theo.
{%- endif %}

## Ba đường thẳng, hai đường độc lập

Một hàng toàn số 0 nghĩa là một trong ba phương trình không nói thêm điều gì mới. Bạn có thể kiểm tra điều này ngay trên các đường thẳng:

$$
l_3 = {{ show.dependency }}
$$

Hãy kiểm tra từng thành phần. Đường thẳng thứ ba là một tổ hợp của hai đường đầu. Vậy khi $l_1 \cdot p = 0$ và $l_2 \cdot p = 0$, bạn có ngay $l_3 \cdot p = 0$: phương trình thứ ba không loại thêm điều gì mà hai phương trình đầu cho phép.

Không ai nói điều này cho phép khử. Nó chỉ lấy hàng trừ hàng cho tới khi một hàng trở thành toàn số 0. Hạng đếm số phương trình **độc lập (independent)**. Bạn không thể thấy điều đó khi nhìn vào $A$: ở đó cả ba hàng trông đều đầy đủ như nhau.

## Ba cách dừng quá sớm

- **Chỉ có số 0 bên dưới các phần tử trụ.** Đó là chỗ bài *Three Matches, One Affine Map* dừng lại. Khi các phần tử trụ được đưa về 1, bạn được

$$
{{ show.E | tex }}
$$

Đây là một dạng bậc thang, nhưng chưa phải dạng rút gọn: điều kiện 4 đòi hỏi cả các số 0 bên trên mỗi phần tử trụ.

- **Để nguyên phần tử trụ như lúc nó xuất hiện.** Khử hết mọi cột nhưng không bao giờ chia một hàng, bạn được

$$
{{ show.G | tex }}
$$

Nó có cùng tập nghiệm, nhưng điều kiện 2 đòi hỏi mỗi phần tử trụ bằng 1. Không có quy tắc đó thì sẽ không có một dạng duy nhất để kết thúc.

- **Ba hàng, nên ba phần tử trụ.** Ma trận đơn vị là dạng rút gọn của một ma trận có ba hàng độc lập. Với một ma trận như vậy, $Ap = 0$ chỉ còn $p = (0, 0, 0)$, và đó không phải điểm ảnh nào. Ma trận của bạn có một hàng thừa.

## Tiếp theo

$R$ có cùng tập nghiệm với $A$, và nó được tạo ra để dễ đọc. Checkpoint tiếp theo sẽ đọc nó.
