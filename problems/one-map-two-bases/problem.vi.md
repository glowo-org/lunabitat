Một máy ảnh lưu một điểm ảnh bằng ba con số: đỏ, xanh lục và xanh lam. Một codec video lưu cùng điểm ảnh đó bằng ba con số khác: một số cho độ sáng và hai số cho màu. OpenCV nói rằng trục $y$ của máy ảnh hướng xuống. OpenGL nói rằng nó hướng lên. Ở đây không ai sai cả. Mỗi bên đã chọn một **cơ sở (basis)**, tức một bộ trục, và viết các con số của mình dọc theo những trục đó.

*A Grid of Your Own* đã cho thấy việc đổi cơ sở làm gì với một vectơ: vectơ vẫn ở nguyên chỗ, còn toạ độ của nó thay đổi. Bài này nói về việc đổi cơ sở làm gì với một **ánh xạ (map)**.

![Một ánh xạ, vẽ trên hai loại giấy. Hình nét đứt là cái đi vào ánh xạ, và hình tím là cái đi ra. Trái: giấy kẻ ô vuông. Phải: giấy kẻ dọc theo các mũi tên $u$ và $v$. Cả hai bức vẽ cho thấy cùng hai hình đó, ở cùng những vị trí.](figure:two_grids)

Hãy nhìn hình bên trái. Trên giấy kẻ ô vuông, ma trận của ánh xạ này là

$$
\begin{bmatrix} 3 & -2 \\ -1 & 2 \end{bmatrix}
$$

và bốn con số này không nói với bạn được nhiều. Bây giờ hãy nhìn hình bên phải. Nó cho thấy cùng ánh xạ đó, chỉ có các đường kẻ trên giấy là khác. Hình nét đứt là một ô của loại giấy này. Hình tím rộng như trước theo hướng của $u$, và dài 4 ô theo hướng của $v$. Trên loại giấy này, ma trận của ánh xạ là

$$
\begin{bmatrix} 1 & 0 \\ 0 & 4 \end{bmatrix}
$$

Vậy một ánh xạ không chỉ có một ma trận. Nó có một ma trận cho mỗi cơ sở, và trong một cơ sở được chọn khéo thì ma trận đó đơn giản.

Code thị giác máy tính dùng điều này suốt. Có lúc bạn biết mình muốn gì trong một cơ sở mà ở đó nó dễ nói, và bạn cần ma trận làm việc đó trên những con số bạn thật sự có. Có lúc một ma trận đến từ một chương trình dùng các trục khác với trục của bạn, và bạn cần cùng ánh xạ đó trong các trục của mình. Cả hai đều làm theo cùng một cách: chuyển sang cơ sở mà ở đó ánh xạ đã biết, áp dụng ánh xạ ở đó, rồi chuyển về.

Bạn cần toạ độ trong một cơ sở (*A Grid of Your Own*), nghịch đảo của một ma trận (*Undoing a Warp*), và tích các ma trận cùng thứ tự của nó, với các chuyển động cứng (rigid motion) $RX + t$ (*Order of Composition*). Bạn làm bằng tay: bạn gõ các vectơ và ma trận vào một biểu mẫu, và mỗi lượt làm bài nhận một bộ số khác.

Ba quy ước dùng cho cả bài. Vectơ là cột. Một ma trận tác động lên vectơ đứng bên phải nó. Và các vectơ của một cơ sở luôn được viết thành các **cột** của một ma trận, gọi là $P$. Đáp án là số nguyên và phân số nhỏ; gõ phân số như `2/3`.
