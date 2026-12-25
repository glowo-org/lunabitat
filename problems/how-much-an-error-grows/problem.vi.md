Hai máy ảnh nhìn một điểm từ rất xa. Mỗi máy ảnh cho bạn một con số, và từ hai con số đó, bạn tính ra điểm nằm ở đâu. Nhưng không máy ảnh nào chính xác tuyệt đối.

Hãy nhìn cảnh từ trên xuống, như trong *The Nearest Thing to an Inverse*. Với điểm $X = (x, y)$, một máy ảnh ở rất xa cho một con số, gọi là **số đọc (reading)** của nó:

$$
b = a \cdot X = a_1 x + a_2 y
$$

Mọi điểm có cùng một số đọc nằm trên một đường thẳng vuông góc với $a$: một **đường ngắm (line of sight)**. Độ dài của $a$ là độ phóng (zoom) của máy ảnh. Hãy đặt mỗi máy ảnh vào một hàng của ma trận $A$, và hai số đọc vào vectơ $b$. Khi đó $AX = b$, và điểm cần tìm là nơi hai đường ngắm cắt nhau: $X = A^{-1} b$.

![Hai cặp máy ảnh cùng nhìn một điểm (đen). Nét liền: các đường ngắm của số đọc chính xác. Nét đứt: các đường ngắm của số đọc nhận được, lệch đi cùng một lượng nhỏ trong cả hai hình. Xanh lá: điểm tính được từ chúng.](figure:same_error)

Trong cả hai hình, mọi số đọc đều lệch cùng một lượng nhỏ. Ở bên trái, điểm bạn tính được hầu như không dời đi. Ở bên phải, nó nằm xa điểm thật. Hai hình chỉ khác nhau ở ma trận $A$.

Mục tiêu của bài này là nhìn vào một ma trận mà biết được, trước khi có số đọc nào, rằng một sai số nhỏ trong những gì bạn đo có thể lớn lên bao nhiêu trong những gì bạn tính ra. Một con số cho biết điều đó: **số điều kiện (condition number)** của ma trận. Có nó, bạn biết đáp án nào tin được, và biết cách viết các phương trình sao cho đáp án của chúng tin được. Thị giác máy tính cần điều này ở mọi nơi nó giải các phương trình lập từ số đo: để tìm một điểm từ hai góc nhìn, một đường thẳng qua các điểm ảnh trên một cạnh (edge), một homography từ các cặp điểm khớp.

Bạn cần biết các [trị kỳ dị (singular value)](concept:svd) của một ma trận, như trong *Turn, Stretch, Turn*, và [nghịch đảo của ma trận hai hàng](concept:matrix-inverse), như trong *Undoing a Warp*.

Các quy ước sau dùng cho cả bài:

- Vectơ là cột, trong câu thì viết là $(x, y)$. Trong cảnh, $x$ hướng sang phải và $y$ hướng lên.
- $\lVert v \rVert$ là độ dài của vectơ $v$.
- Bạn tính bằng tay và gõ đáp án vào một biểu mẫu; mỗi lượt làm bài nhận những con số khác. Gõ phân số như `5/11`, số thập phân như `0.35` và căn bậc hai như `sqrt(7)`.
