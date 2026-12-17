## Một cách, và chỉ một

$a = {{ a }}$ và $b = {{ b }}$: {{ a | abs }} bước {{ "dọc theo" if a > 0 else "lùi dọc theo" }} $u$, rồi {{ b | abs }} bước {{ "dọc theo" if b > 0 else "lùi dọc theo" }} $v$, và bạn đứng trên $w$.

![$w$ của bạn trên lưới nghiêng của $u$ và $v$, và đường đi tới đó.](figure:your_address)

Hãy nhìn lưới. Các đường của nó đi theo hai hướng khác nhau, vì $u$ và $v$ không nằm trên cùng một đường thẳng. Điều đó cho bạn hai sự thật, đúng với mọi điểm của mặt phẳng.

- **Mọi điểm đều tới được.** Lưới phủ kín cả mặt phẳng. Dù $w$ là điểm nào, hai phương trình vẫn có nghiệm (là phân số, khi $w$ nằm giữa các đường). Bao tuyến tính (span) của $u$ và $v$ là cả mặt phẳng.
- **Mỗi điểm chỉ tới được theo đúng một cách.** Một điểm có một vị trí trên lưới, nên hai hệ số của nó là một địa chỉ của nó, tốt ngang với $x$ và $y$ của nó.
{% if thin %}
$u$ và $v$ của bạn gần như nằm trên một đường thẳng, nên các ô của lưới dài và hẹp. Nhưng các đường vẫn cắt nhau, và thế là đủ cho cả hai sự thật.
{% endif %}
Bây giờ cho $v$ là một bội của $u$, để cả hai nằm trên cùng một đường thẳng. Khi đó cả hai sự thật đều sai. Mọi tổ hợp đều nằm trên đường thẳng đó: một điểm ngoài đường thẳng thì không tới được, còn một điểm trên nó thì tới được theo vô số cách. Hãy thử:

![Kéo đầu mũi tên $u$ và $v$. {% if carried == 'w' %}Điểm $w$ giữ nguyên địa chỉ của nó trên lưới, $a = {{ a }}$ và $b = {{ b }}$.{% else %}Điểm $q = {{ carried_walk }}$ giữ nguyên địa chỉ của nó trên lưới. ($w$ nằm quá xa so với khung nhìn này, nhưng nó cũng giữ nguyên địa chỉ.){% endif %} Đặt $v$ lên đường thẳng của $u$, và cả lưới sập xuống đường thẳng đó.](figure:drag_the_arrows)

## Vectơ không chia được cho nhau

Có thể bạn muốn tìm một hệ số bằng cách chia $w$ cho $u$, theo từng phần tử. Ở đây cách đó cho ${{ div_x }}$ từ các phần tử $x$ và ${{ div_y }}$ từ các phần tử $y$: hai số khác nhau, và không số nào dùng tới $v$.

![Đường nét đứt chứa mọi bội của $u$. Chia các phần tử $x$ cho bạn bội nằm thẳng trên hoặc dưới $w$. Chia các phần tử $y$ cho bạn bội nằm ngang hàng với $w$. Không bội nào là $w$.](figure:no_division)

Mỗi phép chia chỉ hỏi $u$ nằm vừa trong $w$ bao nhiêu lần, theo một trục duy nhất. Không vectơ nào chia được cho một vectơ khác. Thay vào đó, hãy làm như bạn đã làm: dùng tất cả các phần tử cùng lúc, thành các phương trình có chung ẩn số.

## Tiếp theo

Trong mặt phẳng, hai mũi tên là đủ để tới mọi điểm. Các vectơ tiếp theo có ba phần tử.
