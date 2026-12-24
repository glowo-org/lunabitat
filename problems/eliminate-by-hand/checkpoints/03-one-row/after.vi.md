## Hai vế luôn đi cùng nhau

$$
z = {{ show.zx | tex }} \qquad \begin{bmatrix} a \\ b \\ c \end{bmatrix} = {{ show.abc | tex }}
$$

Ánh xạ của bạn đưa điểm $(x, y)$ tới một điểm có $x' = {{ show.x_formula }}$. Hãy thử với ba điểm của bạn: nó cho đúng giá trị $x'$ mà mỗi cặp điểm ghép yêu cầu.

Lỗi hay gặp là quên làm các bước khử trên vế phải, rồi giải hệ có $U$ ở vế trái và vẫn $x'$ ở vế phải. Phép thử cho thấy ngay lỗi này:

![Với mỗi cặp điểm ghép: $x'$ mà cặp đó yêu cầu, $x'$ mà hàng của bạn cho, và $x'$ mà hàng $w$ với ${Uw = x'}$ cho. Hàng $w$ chỉ đúng với cặp 1.](figure:left_behind)

Hàng 1 không hề đổi, nên cặp thứ nhất vẫn ra đúng. Nhưng điểm thứ hai rơi vào chỗ có ${x' = {{ show.stale_x2 }}}$, trong khi cặp điểm ghép yêu cầu ${{ xs[1] }}$. Ma trận và vế phải là hai nửa của cùng những phương trình: chỉ làm một bước trên một nửa, bạn sẽ có một hệ phương trình khác.

Các bước trên vế phải của bạn là

$$
z_2 = {{ show.zx_work[0] }} = {{ show.zx[1] }} \qquad z_3 = {{ show.zx_work[1] }} = {{ show.zx[2] }}
$$

và $z_3$ dùng $z_2$ mới, không phải phần tử thứ hai của $x'$.

## Tiếp theo

Hàng thứ hai của ánh xạ, $(d, e, f)$, có cùng ma trận $M$ và một vế phải khác. Bạn có phải khử lại từ đầu không?
