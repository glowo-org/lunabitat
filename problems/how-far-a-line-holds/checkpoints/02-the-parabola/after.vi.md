## Một nửa đạo hàm cấp hai

Đặt $r = \sqrt{t^2 + {{ s }}^2}$. Độ dốc (slope) của $r$ là $\frac{t}{r}$, như bạn đã biết từ checkpoint 1. $x'(t)$ của bạn là ${{ show.front }}\frac{t}{r}$, một phân số có cả tử và mẫu đều thay đổi. Quy tắc thương cho

$$
\left(\frac{t}{r}\right)' = \frac{1 \cdot r - t \cdot \frac{t}{r}}{r^2} = \frac{r^2 - t^2}{r^3} = \frac{ {{- s -}} ^2}{r^3}
$$

vì $r^2 - t^2$ bằng ${{ s }}^2$. Tại $t = {{ t0 }}$, ta được $x''({{ t0 }}) = {{ show.dot }}\frac{ {{- s -}} ^2}{ {{- show.r0 -}} ^3} = {{ show.bend }}$.

Bây giờ đến parabol. Số hạng cuối $a\,h^2$ của nó có độ dốc $2a\,h$, và độ dốc của độ dốc đó là $2a$. Số này phải bằng $x''({{ t0 }})$, nên $a$ là **một nửa** của đạo hàm cấp hai (second derivative):

$$
a\,h^2 = \frac{1}{2} \cdot {{ show.bend_par }} \cdot (-{{ show.step }})^2 = {{ show.adds }}
$$

Phần lệch (miss) chỉ còn lại ${{ show.miss }} - {{ show.adds_par }} = {{ show.miss2 }}$.

![Đoạn cuối của bước, phóng to. Xanh dương: đường cong. Cam: đường thẳng. Tím: parabol. Xanh lá: phần lệch của mỗi đường.](figure:two_misses)

Lỗi hay gặp là quên một nửa. Khi đó số hạng này có độ lớn {{ show.twice }}, lớn hơn cả toàn bộ phần lệch.

## Các số hạng của một đường cong

Cách này dùng được cho mọi đường cong trơn $f$, gần một điểm $x$ bất kỳ:

$$
f(x + h) \approx f(x) + f'(x)\,h + \tfrac{1}{2} f''(x)\,h^2
$$

Nó gọi là **xấp xỉ Taylor (Taylor approximation)**. Bạn có thể đi tiếp theo cùng một cách: cộng thêm một số hạng có $h^3$ để khớp thêm một độ dốc nữa, rồi một số hạng có $h^4$, và cứ thế. Khi bước ngắn, mỗi số hạng nhỏ hơn nhiều so với số hạng đứng trước nó.

Nhiều bộ lấy mẫu (sampler) dùng số hạng của parabol. Trong mỗi bước, chúng chạy mạng thêm một lần nữa, và độ dốc thứ hai cho chúng biết độ dốc thay đổi nhanh đến đâu.

## Tiếp theo

Bộ lấy mẫu không biết đường cong, nên nó không bao giờ thấy phần lệch của mình. Làm sao nó biết được một bước là quá dài?
