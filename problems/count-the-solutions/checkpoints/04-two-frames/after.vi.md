## Không có nghiệm

Khung hình {{ show.other }} có các độ lệch ${{ show.off | join(', ') }}$. Ba phép biến đổi hàng như trước để lại

$$
\begin{aligned} {{ show.rows[0] }} &= {{ show.off[0] }} \\ {{ show.rows[1] }} &= {{ show.off_f2 }} \\ 0 &= {{ show.gap }} \end{aligned}
$$

Hai mẫu đầu đòi độ lệch ${{ show.needed }}$ tại điểm ảnh thứ ba, bộ so khớp lại nói ${{ show.off[2] }}$, và khoảng hở (gap) ${{ show.gap }}$ chính là thứ hàng cuối còn lại. Phương trình $0 = {{ show.gap }}$ sai với mọi $u$, $v$ và $h$: hệ này **không có nghiệm**.{% if (show.needed | string).startswith('-') %} Một độ lệch âm cũng là một dấu hiệu: không bề mặt nào phía trước camera có độ lệch âm, nên các mẫu này không thể đến từ một mặt phẳng.{% endif %}

![Cả hai khung hình dọc theo đường thẳng chứa các điểm ảnh của bạn. Khung hình {{ show.flat }}: ba độ lệch nằm trên một đường thẳng. Khung hình {{ show.other }}: độ lệch thứ ba (đỏ) trượt khỏi độ lệch mà đường thẳng đòi hỏi (chấm rỗng) đúng bằng khoảng hở.](figure:two_profiles)

Dọc theo một đường thẳng của ảnh, độ lệch của một mặt phẳng thay đổi đều, còn ba độ lệch của khung hình {{ show.other }} thì không.

## Cả một đường thẳng nghiệm

Khung hình {{ show.flat }} có các độ lệch ${{ show.fit | join(', ') }}$. Ở đây hàng cuối là $0 = 0$, và với $h = 0$, hai hàng trên cho một nghiệm:

$$
q_0 = {{ show.particular | tex }}
$$

Không gian null của $S$ đến từ chính hai hàng đó với vế phải bằng 0. Có một biến tự do, $h$, nên có một nghiệm đặc biệt:

$$
n = {{ show.null | tex }}{% if show.null != show.pixel_line %} \qquad \text{hoặc một bội của nó, chẳng hạn} \qquad {{ show.pixel_line | tex }}{% endif %}
$$

Vectơ này có ý nghĩa trong ảnh. ${{ show.line_formula }} = 0$ là đường thẳng đi qua ba điểm ảnh của bạn, và $Sn = 0$ nói đúng điều đó: mỗi hàng của $S$ là một điểm ảnh $(x, y, 1)$, và tích vô hướng của nó với đường thẳng bằng 0. Tích có hướng của hai trong ba điểm ảnh cũng cho ra cùng đường thẳng đó. Ở checkpoint 2, các hàng là đường thẳng, và không gian null là điểm nằm trên chúng. Ở đây các hàng là điểm, và không gian null là đường thẳng đi qua chúng.

Mọi mặt phẳng đi qua ba mẫu là

$$
q = q_0 + t\,n \qquad \text{với mọi số } t
$$

Ở checkpoint 3, bạn đã chọn một mặt phẳng trong số này theo $h$ của nó, với một vế phải khác. Vì $n$ kết thúc bằng 1 và $q_0$ kết thúc bằng 0, nên $t$ của một nghiệm chính là $h$ của nó.

Cộng $t\,n$ vào một mặt phẳng là cộng thêm $t$ lần một hàm bằng 0 tại cả ba điểm ảnh. Vì vậy ba độ lệch giữ nguyên, và mặt phẳng xoay quanh ba mẫu như một cánh cửa trên bản lề. Trong không gian của $(u, v, h)$, các nghiệm này là một điểm, $q_0$, cộng mọi bội của một hướng: **cả một đường thẳng nghiệm**.

## Một nghiệm

Điểm ảnh thứ tư không nằm trên đường thẳng của ba điểm kia, nên $n$ khác 0 ở đó: nó cho điểm ảnh $({{ Q | join(', ') }})$ giá trị ${{ show.null_at_q }}$. Mặt phẳng $q_0$ cho điểm ảnh đó độ lệch ${{ show.particular_at_q }}$, còn mẫu nói ${{ dq }}$. Vậy

$$
{{ show.particular_at_q }} + t \cdot {{ show.null_at_q_factor }} = {{ dq }} \qquad t = {{ show.step }}
$$

$$
q = q_0 + {{ show.step_n }} = {{ show.best | tex }} \qquad d = {{ show.best_formula }}
$$

![Ảnh làm mặt sàn, và độ lệch là chiều cao. Ba mẫu của khung hình {{ show.flat }} (các cột xanh lam) đứng dọc theo một đường thẳng trên sàn; các mặt phẳng đi qua đỉnh của chúng xoay quanh đường đó (tím, nét đứt), và cột tại $Q$ (cam) chọn ra mặt phẳng xanh lục.](figure:planes_on_a_hinge)

Bốn mẫu, ba mẫu trên một đường thẳng và một mẫu nằm ngoài, cho ba phương trình độc lập với ba ẩn: hạng 3, không có biến tự do, **đúng một** nghiệm.

<!-- page -->

## Đếm số nghiệm

Rút gọn hệ, kể cả vế phải, và nhìn vào hai điều.

- **Một hàng $0 = r$ với $r$ khác 0.** Khi đó hệ không có nghiệm, dù phần còn lại trông thế nào.
- **Nếu không, nhìn vào các biến tự do.** Các nghiệm là một nghiệm cộng không gian null, và số chiều của không gian null bằng số ẩn trừ hạng. Không có biến tự do nào thì có đúng một nghiệm, có một biến tự do thì có cả một đường thẳng nghiệm, có hai thì có cả một mặt phẳng nghiệm.

Một ma trận vuông có hạng nhỏ hơn kích thước của nó thì có một biến tự do, và kèm theo một hàng toàn số 0. Vì vậy với một ma trận như thế, câu trả lời không bao giờ là "đúng một". Nó là không có nghiệm hoặc vô số nghiệm, và vế phải quyết định là trường hợp nào. Ma trận $S$ của bạn cho cả hai, chỉ cách nhau một khung hình.

Bốn chỗ dễ sai:

- **Khoảng hở từ một vế phải bị bỏ quên.** Như ở checkpoint 3, hệ số nhân cuối cùng tác động lên thành phần thứ hai như bước đầu đã để lại, ${{ show.off_f2 }}$. Nếu dùng số ${{ show.off[1] }}$ trên trang, hàng cuối sẽ cho ${{ show.gap_stale }}$.
- **Một hướng trong ảnh không phải là một hướng của nghiệm.** Các điểm ảnh của bạn chạy theo hướng ${{ show.pixel_step | tex }}$ trong ảnh, nhưng $S$ không đưa vectơ đó về 0. Không gian null nằm trong không gian của các ẩn $(u, v, h)$, và thứ nó chứa là một đường thẳng của ảnh.
- **Lại là chuyển vị.** Điểm ảnh thứ ba là một tổ hợp của hai điểm đầu, và các hệ số của tổ hợp đó bị $S^\top$ đưa về 0, chứ không phải $S$. Chúng cho biết các hàng phụ thuộc vào nhau thế nào, giống như các hệ số của ba đường thẳng ở checkpoint 2.
- **Một nghiệm không phải là nghiệm duy nhất.** $q_0$ khớp với ba mẫu, và mọi $q_0 + t\,n$ cũng vậy. Nếu bạn dừng ở nghiệm đầu tiên tìm được, bạn đang khẳng định một độ nghiêng mà ba mẫu chưa bao giờ đo được.

## Thị giác máy tính đếm nghiệm ở đâu

**Điểm tụ.** Ba vạch kẻ làn đường đi qua một điểm cho một ma trận hạng 2, và không gian null của nó là điểm tụ. Các đường thẳng tìm được trong một ảnh thật có nhiễu: ba đường gần như không bao giờ đi qua cùng một điểm ảnh, nên hạng bằng 3 và không gian null chỉ chứa vectơ không. Khi đó câu hỏi trở thành "$p$ nào làm $Ap$ nhỏ nhất?". Đó là bình phương tối thiểu (least squares), ở một khối bài sau.

**Phép biến đổi xạ ảnh là một không gian null.** Trong bài *Homography from Point Matches*, mỗi cặp điểm khớp cho hai phương trình với chín phần tử của $H$, với vế phải bằng 0. Bốn cặp điểm cho một ma trận tám hàng chín cột: hạng 8, và không gian null có số chiều 1. Không gian null đó chính là phép biến đổi xạ ảnh (homography), và một chiều của nó là tỉ lệ tự do của $H$.

**Cấu hình suy biến.** Đặt ba trong bốn điểm đó trên một đường thẳng, ở cả hai ảnh, và hạng giảm xuống dưới 8. Không gian null lớn lên, và không còn một phép biến đổi xạ ảnh duy nhất nào là đáp án. Điều tương tự xảy ra với `cv2.getAffineTransform` khi ba điểm của nó thẳng hàng: ma trận của nó chính là $S$ của bạn. Code ước lượng từ mẫu nhỏ nhất có thể, như bài *Robust Line Fitting*, phải nhận ra những mẫu như vậy và rút mẫu lại.

**Một ma trận cố ý suy biến.** Ma trận cơ bản (fundamental matrix) của bài *Fundamental Matrix from Point Matches* có ba hàng ba cột, và nó phải có hạng 2. Không gian null của nó là một điểm của ảnh, gọi là epipole, nơi mọi đường epipolar của ảnh đó gặp nhau. Thuật toán tám điểm kết thúc bằng việc ép hạng xuống 2.

**Hạng trong số thực dấu phẩy động.** Các số đo được không bao giờ để lại một hàng đúng bằng 0. `np.linalg.matrix_rank` và `scipy.linalg.null_space` không chạy phép khử của bài này: chúng dùng một phép phân tích ở khối bài sau, và coi mọi thứ dưới một ngưỡng là 0. Cách đếm vẫn như vậy.

## Hai dòng cần nhớ

$$
\text{mọi nghiệm của } Ax = b \;=\; \text{một nghiệm} \;+\; \text{không gian null của } A
$$

$$
\text{số chiều của không gian null} = \text{số cột} - \text{hạng}
$$
