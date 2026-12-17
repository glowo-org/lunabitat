## Hàng thứ nhất của ánh xạ

$$
z = {{ show.zx | tex }} \qquad \begin{bmatrix} a \\ b \\ c \end{bmatrix} = {{ show.abc | tex }}
$$

Ánh xạ của bạn đưa điểm $(x, y)$ tới một điểm có $x' = {{ show.x_formula }}$. Hãy thử nó trên các cặp điểm ghép:

$$
M \begin{bmatrix} a \\ b \\ c \end{bmatrix} = {{ M | tex }} {{ show.abc | tex }} = {{ xs | tex }}
$$

Hàng $i$ của tích này là $a\,x_i + b\,y_i + c$: giá trị $x'$ mà ánh xạ cho điểm của cặp $i$. Cả ba đều ra đúng như các cặp điểm ghép yêu cầu. Bạn có thể kiểm tra mọi nghiệm của một hệ tuyến tính theo cách này, và phép kiểm tra không cần tới $U$ hay các hệ số nhân.

## Hai cách làm sai

**Bỏ quên vế phải.** $z$ không phải là $x'$. Phần tử thứ hai của nó là

$$
z_2 = {{ show.zx_work[0] }} = {{ show.zx[1] }}
$$

và phần tử thứ ba dùng $z_2$ mới này, chứ không dùng phần tử thứ hai của $x'$:

$$
z_3 = {{ show.zx_work[1] }} = {{ show.zx[2] }}
$$

Nếu bạn giải với $U$ ở vế trái và chính $x'$ ở vế phải, bạn được một hàng chỉ đúng với một cặp điểm ghép. Hàng 1 không hề đổi, nên nó vẫn đưa điểm thứ nhất của bạn tới đúng $x'$. Nhưng nó đưa điểm thứ hai tới $x' = {{ show.stale_x2 }}$, trong khi cặp điểm ghép yêu cầu ${{ xs[1] }}$. Ma trận và vế phải là hai nửa của cùng các phương trình. Một bước chỉ làm trên một nửa sẽ để lại cho bạn một hệ khác.

![Mỗi cột một cặp điểm ghép: giá trị $x'$ mà cặp đó yêu cầu, giá trị $x'$ mà hàng ánh xạ của bạn cho, và giá trị $x'$ mà hàng giải từ $U$ với chính $x'$ cho. Hàng đó chỉ đúng với cặp 1.](figure:left_behind)

**Bắt đầu từ trên.** Hàng đầu của $U$ chứa cả ba ẩn. Đọc ra $a = z_1 / u_{11} = {{ show.top_a }}$ từ hàng đó là coi $b$ và $c$ bằng không. Chỉ hàng cuối mới giải riêng được, nên phép thế đi từ dưới lên: $c$, rồi $b$, rồi $a$.

## Tiếp theo

Ánh xạ còn một hàng thứ hai, $(d, e, f)$. Hệ của nó có cùng ma trận $M$, với toạ độ $y$ của các điểm rơi ở vế phải. Khử lại lần nữa sẽ cho cùng $U$ và cùng ba hệ số nhân. Chỉ có vế phải là mới.
