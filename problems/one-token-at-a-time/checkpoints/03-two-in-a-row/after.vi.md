## Nhân dọc theo một đường đi

![Mỗi đường đi từ trái sang phải là một kiểu câu, và xác suất của nó là tích dọc theo đường đi. Các đường có tích màu xanh lá có ít nhất một tính từ, và đường trên cùng có hai.](figure:tree)

Hãy cho mô hình viết hai từ này nhiều lần. Trong tất cả các câu, phần bắt đầu bằng `{{ two.x }}` là {{ path.a }}. Trong số các câu đó, phần được viết tiếp bằng một tính từ là {{ path.n }}: ${{ path.n_sum }}$, hai dòng của bảng sau `{{ two.x }}`. Vậy bạn cần một phần của một phần, và đó là một tích:

$$
P(\text{cả hai là tính từ}) = {{ path.a }} \cdot {{ path.n }} = {{ path.pair }}
$$

Đây là quy tắc của checkpoint 2, với $P(A)$ được chuyển sang vế bên kia:

$$
P(A \text{ và } B) = P(A) \cdot P(B \mid A)
$$

Lỗi hay gặp là dùng bảng thứ nhất hai lần: ${{ path.a }} \cdot {{ path.a }} = {{ path.same }}$. Nhưng từ thứ hai không bao giờ được rút từ bảng đó. Nó có bảng riêng, được lập sau khi có từ đứng trước nó.

## Cộng các đường đi

Bốn đường đi là các dòng của một bảng mới, bảng của hai từ. Chúng cộng lại là 1, và bảng này dùng được như bảng của checkpoint 1. "Ít nhất một tính từ" đúng trên ba dòng của nó. Phần còn lại chỉ là dòng thứ tư, nên bắt đầu từ đó thì nhanh hơn:

$$
P(\text{ít nhất một}) = 1 - {{ path.not_a }} \cdot {{ path.not_m }} = 1 - {{ path.none }} = {{ path.some }}
$$

Một câu dài hơn chỉ làm đường đi dài hơn: xác suất của nó là tích các khả năng của mọi từ trong câu, mỗi từ lấy từ bảng của chính nó. Học tăng cường (reinforcement learning) cho mô hình lớn thay đổi con số này. Nó làm cho những câu trả lời được thưởng có xác suất cao hơn, và những câu khác thấp hơn.

Vậy dù muốn biết điều gì, bạn hãy tìm các dòng mà ở đó nó xảy ra rồi cộng chúng lại. Khi một số dòng đã bị gạch bỏ, hãy chia cho phần còn lại. Luyện tiếp điều này trong *What a Flag Is Worth*, nơi bạn thấy một dấu hiệu, và hỏi nguyên nhân của nó có khả năng bao nhiêu.
