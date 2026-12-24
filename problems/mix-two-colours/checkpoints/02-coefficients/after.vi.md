## Có một cách, và chỉ một

Các phần tử $x$ cho một phương trình, các phần tử $y$ cho một phương trình nữa:

$$
{{ eq_x }} \qquad {{ eq_y }}
$$

Giải cả hai cùng lúc, ta được $a = {{ a }}$ và $b = {{ b }}$: đi {{ a | abs }} bước {{ "dọc theo" if a > 0 else "lùi dọc theo" }} $u$, rồi {{ b | abs }} bước {{ "dọc theo" if b > 0 else "lùi dọc theo" }} $v$, là bạn đứng ở $w$. Phương trình nào cũng chứa cả hai ẩn. Vì thế không thể lấy $w$ chia cho $u$ theo từng phần tử: làm vậy là bỏ quên $v$.

![$w$ của bạn trên lưới nghiêng của $u$ và $v$, và đường đi tới đó.{% if thin %} $u$ và $v$ của bạn gần như nằm trên cùng một đường thẳng, nên các ô dài và hẹp, nhưng các đường vẫn cắt nhau.{% endif %}](figure:your_address)

Hãy nhìn lưới. Các đường của nó đi theo hai hướng khác nhau, vì $u$ và $v$ không nằm trên cùng một đường thẳng. Từ đó có hai điều đúng với mọi điểm của mặt phẳng.

- **Điểm nào cũng tới được.** Lưới phủ kín cả mặt phẳng. Nếu điểm nằm giữa các đường, hệ số của nó là phân số.
- **Mỗi điểm chỉ có đúng một cách để tới.** Một điểm chỉ có một chỗ trên lưới, nên hai hệ số chính là địa chỉ của nó.

Tập hợp mọi điểm mà $u$ và $v$ tới được, với hệ số bất kỳ, gọi là **bao tuyến tính (span)** của chúng. Ở đây, bao tuyến tính là cả mặt phẳng.

Bây giờ đặt $v$ lên đường thẳng của $u$, và cả hai điều trên không còn đúng. Mọi tổ hợp đều nằm trên đường thẳng đó: điểm nằm ngoài đường thẳng thì không tới được, còn điểm nằm trên nó thì có vô số cách để tới.

![{% if carried == 'w' %}$w${% else %}Điểm $q = {{ carried_walk }}${% endif %} di chuyển theo lưới và giữ nguyên địa chỉ. Đặt $v$ lên đường thẳng của $u$, cả lưới sẽ sập xuống đường thẳng đó.](figure:drag_the_arrows)

## Tiếp theo

Trong mặt phẳng, hai mũi tên là đủ để tới mọi điểm. Các vectơ tiếp theo có ba phần tử.
