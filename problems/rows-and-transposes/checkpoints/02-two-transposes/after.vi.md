## Thứ tự bị đảo ngược

$$
(AB)^\top = B^\top A^\top = {{ Bt | tex }} {{ At | tex }} = {{ C | tex }}
$$

Chuyển vị (transpose) của một tích là tích của các chuyển vị **theo thứ tự ngược lại**. Đường dài cũng cho cùng kết quả:

$$
A = {{ A | tex }} \qquad B = {{ B | tex }} \qquad AB = {{ AB | tex }}
$$

và $AB$, chuyển vị lên, là ma trận ở trên. Nếu bạn dừng sớm một bước, bạn đưa cho thư viện chính $AB$, và nó đọc ma trận đó như dạng lưu của một ánh xạ khác.

Nhân hai ma trận theo đúng thứ tự được cho thì ra

$$
A^\top B^\top = {{ At | tex }} {{ Bt | tex }} = {{ C_swapped | tex }}
$$

Đó là $(BA)^\top$: dạng lưu của "trước $A$, rồi $B$". Hai ánh xạ chạy sai thứ tự, và chữ F rơi vào một chỗ khác.

![Xanh lục: nơi $e_1$ và $e_2$ rơi vào sau "trước $B$, rồi $A$", ánh xạ mà đề hỏi, cùng chữ F đi theo chúng. Đỏ, nét đứt: cũng vậy, nhưng sau "trước $A$, rồi $B$". Chữ F có thể bị ép gần như dẹt; các mũi tên vẫn cho thấy ánh xạ.](figure:wrong_order)

## Vì sao: đi theo một bảng

Lấy một bảng $P$ bất kỳ gồm các điểm dạng hàng, chẳng hạn các góc của chữ F. Checkpoint 1 đã cho thấy bảng đi qua một ánh xạ thế nào: nhân nó ở bên phải với ma trận chuyển vị. Đưa nó qua $B$, rồi đưa kết quả qua $A$:

$$
(P\,B^\top)\,A^\top = P\,(B^\top A^\top)
$$

![Chữ F dưới dạng một bảng $P$ chứa các góc của nó, đưa qua $B$ rồi qua $A$. Chữ có thể bị ép gần như dẹt; các mũi tên vẫn cho thấy $e_1$ và $e_2$ đã đi tới đâu.](figure:chain)

Bạn được dời dấu ngoặc, nên hai bước là một tích với $B^\top A^\top$. Nhưng hai bước gộp lại cũng là một ánh xạ $AB$, và bảng đi qua nó thành $P\,(AB)^\top$. Cả hai đều đúng với mọi bảng $P$, nên hai ma trận bằng nhau: $(AB)^\top = B^\top A^\top$.

Một cột gặp các ánh xạ của nó từ phải sang trái: trong $ABx$, vectơ gặp $B$ trước. Một hàng gặp chúng từ trái sang phải: trong $x^\top B^\top A^\top$, vectơ vẫn gặp $B$ trước. Chuyển vị đảo ngược thứ tự các thừa số và chuyển vị từng thừa số.

## Vì sao: đếm hàng và cột

Cho $A$ có $m$ hàng và $n$ cột, và $B$ có $n$ hàng và $k$ cột, để $AB$ tồn tại. Khi đó $B^\top$ có $k$ hàng và $n$ cột, và $A^\top$ có $n$ hàng và $m$ cột. Vậy $B^\top A^\top$ khớp. $A^\top B^\top$ sẽ cần $m = k$, và thường thì bạn còn không lập được nó.

![Vẽ với $m = 2$, $n = 3$, $k = 4$. Trên: $B^\top A^\top$ khớp. Dưới: $A^\top B^\top$ không khớp.](figure:shapes_fit)

Với hai ma trận vuông, như của bạn, bạn lập được cả hai thứ tự. Đó chính là lúc thứ tự sai lọt qua mà không ai để ý.

Quy tắc của checkpoint 1 đã là quy tắc này rồi. Một điểm $p$ là một ma trận có một cột, và $(Mp)^\top = p^\top M^\top$ là chuyển vị của một tích, với thứ tự bị đảo ngược.

## Tiếp theo

Một tích vô hướng cũng là một tích của hai ma trận, một tích rất nhỏ. Nhìn theo cách đó, phép chuyển vị có việc thứ hai, và đó là việc hữu ích hơn.
