Máy ảnh lưu một điểm ảnh bằng ba con số: đỏ, xanh lá và xanh dương. Một codec video cũng lưu điểm ảnh đó bằng ba con số, nhưng là ba số khác: một số cho độ sáng và hai số cho màu. OpenCV nói trục $y$ của máy ảnh hướng xuống. OpenGL nói nó hướng lên. Không ai sai cả. Mỗi bên đã chọn một **cơ sở (basis)**, tức một bộ trục, và viết các con số của mình theo bộ trục đó.

Đổi sang cơ sở khác thì một vectơ có toạ độ khác. Còn một **ánh xạ (map)** thì có ma trận khác:

![Cùng một ánh xạ, vẽ trên hai loại giấy. Hình nét đứt đi vào, hình tím đi ra. Chỉ có các đường kẻ trên giấy là khác nhau.](figure:two_grids)

$$
\text{theo ô vuông:} \ \begin{bmatrix} 3 & -2 \\ -1 & 2 \end{bmatrix} \qquad\qquad \text{theo } u \text{ và } v\text{:} \ \begin{bmatrix} 1 & 0 \\ 0 & 4 \end{bmatrix}
$$

Nhìn ma trận thứ nhất, bạn không biết được gì nhiều. Ma trận thứ hai thì đọc được ngay: dọc theo $u$ không có gì thay đổi, còn dọc theo $v$ mọi thứ dài ra gấp 4 lần.

Trong thị giác máy tính, thường thì bạn biết một ánh xạ trong bộ trục này, nhưng các con số bạn có lại viết theo bộ trục khác. Mục tiêu của bài này là tìm ma trận của chính ánh xạ đó trong bộ trục mà bạn cần. Lúc nào cũng làm theo một cách: chuyển sang cơ sở mà ở đó bạn đã biết ánh xạ, áp dụng ánh xạ ở đó, rồi chuyển về.

Bạn cần biết [toạ độ trong một cơ sở](concept:basis-and-dimension), như trong *A Grid of Your Own*, [ma trận nghịch đảo (inverse)](concept:matrix-inverse), như trong *Undoing a Warp*, và [tích các ma trận](concept:matrix-multiplication) cùng thứ tự của các thừa số, như trong *Order of Composition*. Bạn tính bằng tay rồi gõ các vectơ và ma trận vào một biểu mẫu, và mỗi lượt làm bài nhận một bộ số khác.

Vectơ là vectơ cột, và ma trận tác động lên vectơ đứng bên phải nó. Các vectơ của một cơ sở luôn được viết thành các **cột** của một ma trận, gọi là $P$. Đáp án là số nguyên và phân số nhỏ; gõ phân số như `2/3`.
