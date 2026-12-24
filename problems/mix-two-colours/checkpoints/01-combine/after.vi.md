## Hệ số nào đi với vectơ nấy

Bạn đã đi {{ alpha | abs }} bước {{ "dọc theo" if alpha > 0 else "lùi dọc theo" }} $u$ và {{ beta | abs }} bước {{ "dọc theo" if beta > 0 else "lùi dọc theo" }} $v$, rồi dừng lại ở

$$
p = {{ expr }} = {{ combo | tex }}
$$

![Đường đi của bạn tới $p$, trên các ô mà $u$ và $v$ vẽ ra. Nét đứt: đi dọc theo $v$ trước.{% if thin %} $u$ và $v$ của bạn gần như nằm trên cùng một đường thẳng, nên các ô dài và hẹp.{% endif %}](figure:your_walk)

Bạn có thể đi dọc theo $v$ trước: khi đó bạn đi vòng phía bên kia của cùng hình bình hành, và vẫn tới đúng $p$. Nhưng mỗi hệ số, kèm theo dấu của nó, phải đi với đúng vectơ của mình. Đưa ${{ alpha }}$ cho $v$ và ${{ beta }}$ cho $u$, bạn sẽ tới một chỗ khác:

$$
{{ expr_swapped }} = {{ combo_swapped | tex }}
$$

## Tiếp theo

Vẫn hai mũi tên đó, và một điểm bạn chưa đi tới. $u$ và $v$ có tới được nó không, và với những hệ số nào?
