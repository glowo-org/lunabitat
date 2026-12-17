## Bạn đã dừng ở đâu

Bạn đi {{ alpha | abs }} bước {{ "dọc theo" if alpha > 0 else "lùi dọc theo" }} $u$ và {{ beta | abs }} bước {{ "dọc theo" if beta > 0 else "lùi dọc theo" }} $v$, và dừng lại ở

$$
p = {{ expr }} = {{ combo | tex }}
$$

![Đường đi của bạn tới $p$, trên các ô mà $u$ và $v$ vẽ ra. Nét đứt: đi theo thứ tự ngược lại, dọc theo $v$ trước. Nó cũng kết thúc ở chính $p$.](figure:your_walk)

Hãy nhìn hai lối đi trong hình. Chúng đi vòng quanh cùng một hình bình hành, nên **thứ tự không quan trọng**. Các phần tử chỉ là những con số bình thường, và các con số cộng theo thứ tự nào cũng được.

**Mỗi hệ số thuộc về vectơ của nó.** Đưa ${{ alpha }}$ cho $v$ và ${{ beta }}$ cho $u$, và bạn đi tới một chỗ khác:

$$
{{ expr_swapped }} = {{ combo_swapped | tex }}
$$

![Màu đỏ: đường đi khi hai hệ số bị đổi chỗ cho nhau. Nó không kết thúc ở $p$.](figure:swapped)

Dấu trừ cũng thuộc về vectơ của nó như vậy. Khi một tổ hợp ra sai, hãy kiểm tra các dấu trước tiên.
{% if thin %}
$u$ và $v$ của bạn gần như nằm trên một đường thẳng, nên các ô dài và hẹp, và đường đi tới một điểm ở gần có thể phải đi rất xa rồi mới quay về.
{% endif %}
## Câu hỏi phía sau

Các hệ số khác đưa bạn tới các điểm khác. Tất cả các điểm mà $u$ và $v$ cùng nhau đi tới được, với bất kỳ hệ số nào (cả phân số và số âm), được gọi là **bao tuyến tính (span)** của $u$ và $v$.

$p$ của bạn nằm trong bao tuyến tính: bạn vừa đi tới đó. Một điểm khác có nằm trong đó không? Câu hỏi này khó hơn, vì không ai cho bạn biết các hệ số.

## Tiếp theo

Vẫn hai mũi tên đó, và một điểm mà bạn chưa đi tới. $u$ và $v$ có tới được nó không, và với những hệ số nào?
