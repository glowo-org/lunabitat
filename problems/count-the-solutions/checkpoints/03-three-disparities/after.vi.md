## Độ lệch mà mẫu thứ ba phải có

Khử cột thứ nhất cần các hệ số nhân (multiplier) ${{ show.l21 }}$ và ${{ show.l31 }}$, và khử cột thứ hai cần ${{ show.l32 }}$. Hệ trở thành

$$
\begin{aligned} {{ show.rows[0] }} &= {{ dis[0] }} \\ {{ show.rows[1] }} &= {{ show.f2 }} \\ 0 &= k - {{ show.k }} \end{aligned}
$$

Hàng cuối đã mất cả ba ẩn, nên $S$ có hai phần tử trụ: hạng 2. Và phương trình còn lại ở hàng đó chỉ đúng khi

$$
k = {{ show.k }}
$$

## Ba điểm ảnh trên một đường thẳng

Vì sao độ lệch thứ ba không có lựa chọn nào khác? Hãy nhìn ba điểm ảnh của bạn: chúng nằm trên một đường thẳng của ảnh. Bắt đầu ở điểm ảnh thứ nhất và đi bước dẫn tới điểm ảnh thứ hai. Điểm ảnh thứ ba bằng điểm ảnh thứ nhất cộng ${{ show.t }}$ lần bước đó.

Dọc theo một đường thẳng của ảnh, độ lệch của một mặt phẳng thay đổi đều. Vậy độ lệch thứ ba bằng độ lệch thứ nhất cộng ${{ show.t }}$ lần lượng thay đổi từ độ lệch thứ nhất sang độ lệch thứ hai:

$$
{{ show.t_work }} = {{ show.k }}
$$

![Độ lệch dọc theo đường thẳng chứa các điểm ảnh của bạn, theo $x$. Hai mẫu đầu xác định một đường thẳng, và độ lệch thứ ba phải nằm trên đường đó.](figure:disparity_line)

Phép khử không biết gì về đường thẳng, vậy mà nó tìm ra cùng một con số. Ba mẫu dọc theo một đường thẳng của ảnh chỉ cho thấy một lát cắt qua bề mặt. Chúng hoặc khớp với nhau, hoặc không. Dù thế nào, chúng cũng không nói gì về việc bề mặt nghiêng ra sao về hai bên của lát cắt đó.

## Suy biến, định thức 0, hạng nhỏ hơn 3

Bài *Undoing a Warp* gọi một ma trận là **suy biến (singular)** khi định thức của nó bằng 0, và cho thấy định thức là tích của các phần tử trụ mà phép khử để lại trên đường chéo. Phép khử của bạn để lại một số 0 ở vị trí thứ ba trên đường chéo. Vậy $S$ suy biến. Với một ma trận ba hàng ba cột, ba phát biểu sau nói cùng một điều: suy biến, định thức bằng 0, hạng nhỏ hơn 3. Bài đó cũng đã gặp ma trận của bạn: với các hàng $(x_i, y_i, 1)$, định thức bằng 0 khi và chỉ khi ba điểm thẳng hàng.

Rất dễ nói thêm "và một hệ suy biến thì không giải được". Hệ của bạn giải được, với $k$ phù hợp. Khi đó phương trình thứ ba lặp lại hai phương trình đầu, và còn lại hai phương trình cho ba ẩn. Ẩn không có phần tử trụ, $h$, là tự do: chọn nó, rồi hai hàng cho ra $v$ và sau đó $u$. Với $h = {{ h0 }}$, ta có

$$
q = {{ show.plane | tex }} \qquad d = {{ show.plane_formula }}
$$

Thay hai điểm ảnh đầu của bạn vào: bạn được ${{ dis[0] }}$ và ${{ dis[1] }}$, và điểm ảnh thứ ba cho ${{ show.k }}$.

## Ba chỗ dễ sai

- **Bỏ quên vế phải.** Hệ số nhân ${{ show.l32 }}$ của bước cuối nhân với thành phần thứ hai như bước đầu đã để lại, ${{ show.f2 }}$, chứ không phải số ${{ dis[1] }}$ trên trang. Nếu dùng ${{ dis[1] }}$, bạn sẽ được $k = {{ show.k_stale }}$.
- **Ẩn tự do đi qua dấu bằng.** Trong các hàng ở trên, các số hạng chứa $h$ nằm ở vế trái. Khi bạn giải theo $u$ và $v$, chúng chuyển sang vế phải, và ở đó chúng đổi dấu. Nếu bạn giữ dấu như ở vế trái, mặt phẳng bạn tìm được cho điểm ảnh thứ nhất độ lệch ${{ show.signed_at_1 }}$, chứ không phải ${{ dis[0] }}$.
- **Ẩn tự do không thay đổi một mình.** $u$ và $v$ đi với $h = 0$ không đi được với $h = {{ h0 }}$: ghép chúng lại sẽ cho điểm ảnh thứ nhất độ lệch ${{ show.alone_at_1 }}$. Khi $h$ thay đổi, bạn phải giải lại hai hàng.

## Tiếp theo

Một giá trị của $h$ cho một mặt phẳng. Checkpoint tiếp theo mô tả tất cả các mặt phẳng đó cùng lúc, rồi tìm xem cần gì để chỉ còn lại một mặt phẳng.
