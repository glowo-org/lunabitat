## Kết quả cho thấy gì

Phép biến dạng làm hai bước, bước này sau bước kia: trước là $A$, sau là phép tịnh tiến (shift) $t$. Đường quay về hoàn tác chúng theo thứ tự ngược lại. Nó bỏ $t$ đi trước, rồi hoàn tác $A$:

$$
z = A^{-1}(w - t) = A^{-1} w - A^{-1} t
$$

![Đường quay về từ điểm ảnh $w$: trước hết bỏ $t$ đi (màu xanh mòng két), rồi hoàn tác $A$ (màu tím). Bạn đến điểm nguồn $z$.](figure:way_back)

Với điểm ảnh của bạn: $w - t = ({{ show.moved | join(", ") }})$, và $A^{-1}$ đưa điểm đó tới

$$
z = \left({{ show.source | join(", ") }}\right)
$$

Đưa $z$ vào $G$, nó rơi đúng vào $({{ pixel | join(", ") }})$.

Để có $A^{-1}$, hãy đổi chỗ hai phần tử trên đường chéo của $A$, đổi dấu hai phần tử còn lại, và chia mọi phần tử cho $\det A = {{ show.det }}$:

$$
A^{-1} = {{ show.inv_det }} {{ show.adj | tex }} \qquad N = {{ show.N | tex }}
$$

Phần tịnh tiến của $N$ là $-A^{-1} t = \left({{ show.back | join(", ") }}\right)$, chứ không phải $-t = ({{ show.minus_t | join(", ") }})$. Trên đường quay về, phép tịnh tiến được bỏ đi trước khi $A^{-1}$ tác động, nên nó cũng đi qua $A^{-1}$ như mọi thứ khác.

Phép chia cho $\det A$ nối checkpoint này với checkpoint trước. Phép biến dạng nhân mọi diện tích với ${{ show.det }}$, nên đường quay về nhân nó với ${{ show.inv_det }}$. Một phép biến dạng có định thức bằng 0 thì không có đường quay về nào cả.

Nếu checkpoint này khó hơn mức đáng lẽ, bài luyện tập dành cho nó là *Undoing a Warp*.

## Tiếp theo

Một ước lượng thứ hai của một phép biến dạng, và một chỗ sai trong đó.
