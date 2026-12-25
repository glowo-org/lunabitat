{%- set b = bl -%}
## Trung bình giữ nguyên, chi tiết nhỏ dần

$B$ có hai loại vectơ riêng (eigenvector).

Một ảnh phẳng (flat image), tức mọi điểm ảnh bằng nhau, như $(1, 1, 1)$, thì giữ nguyên, vì ba trọng số của kernel có tổng bằng 1. Trị riêng (eigenvalue) của nó là $1$. Một ma trận không có phần tử âm và có tổng mỗi hàng bằng 1 được gọi là **ma trận Markov (Markov matrix)** (có sách đòi điều đó ở các cột). Nó luôn giữ nguyên ảnh phẳng.

Một ảnh chỉ có chi tiết, tức các điểm ảnh có tổng bằng 0, thì chỉ bị nhân với một số. Mỗi điểm ảnh {% if b.keeps_nothing %}không giữ lại gì của chính nó{% else %}giữ lại ${{ b.centre }}$ của chính nó{% endif %} và nhận ${{ b.a }}$ của mỗi điểm ảnh còn lại, mà tổng của hai điểm ảnh đó đúng bằng số đối của nó. Vậy trị riêng là ${{ b.centre }} - {{ b.a }} = {{ b.lam }}$.

Bức ảnh của bạn bằng một ảnh phẳng cộng với các chi tiết, và mỗi phần được nhân với luỹ thừa của trị riêng của nó:

$$
x_0 = {{ b.mean }} \begin{bmatrix} 1 \\ 1 \\ 1 \end{bmatrix} + {{ b.detail | tex }} \qquad x_{ {{ b.k }} } = 1^{ {{ b.k }} } \cdot {{ b.mean }} \begin{bmatrix} 1 \\ 1 \\ 1 \end{bmatrix} + {{ b.lam_k }} {{ b.detail | tex }} = {{ b.xk | tex }}
$$

Vậy $f = {{ b.lam_k }} = {{ b.f }}$, còn trung bình ${{ b.mean }}$ thì sau bao nhiêu lượt vẫn còn đó.

![Các điểm ảnh của bạn sau từng lượt. Mỗi lượt nhân mỗi chi tiết với ${{ b.lam }}$. Trung bình không hề thay đổi.](figure:passes)

{% if b.negative -%}
Trị riêng ${{ b.lam }}$ của bạn là số âm. Mỗi lượt đẩy từng điểm ảnh sang phía bên kia của trung bình, nên điểm ảnh sáng nhất trở thành tối nhất. Lý do là một điểm ảnh giữ lại phần của chính nó ít hơn phần nó lấy từ mỗi hàng xóm. Chi tiết vẫn mất dần, vì mỗi lượt chỉ để lại ${{ b.size }}$ độ lớn của nó.
{%- else -%}
Trị riêng ${{ b.lam }}$ của bạn là số dương, nên mọi điểm ảnh vẫn ở phía cũ của trung bình và sau mỗi lượt lại gần trung bình hơn.
{%- endif %}

## Trung bình không nhỏ đi

Lỗi hay gặp là nhân cả bức ảnh với ${{ b.f }}$. Kết quả là $({{ b.darker | join(",\\ ") }})$, và trung bình cũng bị nhân với ${{ b.f }}$. Nhưng phép làm mờ (blur) của bạn chỉ chuyển độ sáng từ điểm ảnh này sang điểm ảnh khác, không làm mất chút nào.

Trên ảnh thật cũng vậy. Với phép làm mờ Gauss (Gaussian blur), các hoa văn nhỏ mịn có trị riêng nhỏ, còn các hình lớn có trị riêng gần 1. Vì vậy, khi làm mờ nhiều lượt, nhiễu mất trước, còn các hình lớn mãi về sau mới mất.

## Tiếp theo

Phép làm mờ của bạn giữ nguyên trung bình. Bước cuối dùng một bộ lọc có các trọng số không có tổng bằng 1: các con số lớn lên sau mỗi lượt, và có một hoa văn lớn nhanh nhất.
