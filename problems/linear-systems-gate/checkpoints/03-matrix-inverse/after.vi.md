## Bỏ phép dịch trước

Phép biến dạng gồm hai bước: trước là $A$, sau là phép dịch (shift) $t$. Trên đường quay về, bước làm sau cùng được hoàn tác trước: bỏ $t$ đi, rồi mới hoàn tác $A$ bằng **ma trận nghịch đảo** (inverse) của nó:

$$
z = A^{-1}(w - t) = A^{-1} w - A^{-1} t
$$

![Đường quay về từ điểm ảnh $w$: trước hết bỏ $t$ (xanh mòng két), rồi hoàn tác $A$ (tím). Bạn tới điểm nguồn $z$.](figure:way_back)

Với điểm ảnh của bạn, $w - t = ({{ show.moved | join(", ") }})$, và $A^{-1}$ đưa nó tới $z = \left({{ show.source | join(", ") }}\right)$.

Hai bước đó cũng cho ra ma trận $N$. Hai cột đầu của nó là $A^{-1}$, cột cuối là $-A^{-1} t$:

$$
A^{-1} = {{ show.inv_det }} {{ show.adj | tex }} \qquad N = {{ show.N | tex }}
$$

Lỗi hay gặp ở đây là viết $-t = ({{ show.minus_t | join(", ") }})$ vào cột cuối của $N$. Phép dịch được bỏ đi trước khi $A^{-1}$ tác động, nên $A^{-1}$ tác động lên cả nó, và cột cuối phải là $\left({{ show.back | join(", ") }}\right)$.

Nếu checkpoint này khó hơn mức đáng lẽ, bài luyện tập dành cho nó là *Undoing a Warp*.

## Tiếp theo

Một phép biến dạng được ước lượng lần thứ hai, và lần này có chỗ không ổn.
