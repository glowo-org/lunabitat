Một điểm nằm ở đâu đó trong một cảnh, và vài máy ảnh nhìn nó từ rất xa. Mỗi máy ảnh báo lại nó thấy điểm đó ở đâu, và từ các báo cáo này, bạn muốn tìm ra chính điểm đó. Thị giác máy tính gọi việc này là **tam giác đạc (triangulation)**.

Hãy nhìn cảnh từ trên xuống. Một máy ảnh ở rất xa vẽ cảnh lên một đường thẳng, giống như hình vẽ trong *Where the Basis Lands* vẽ không gian lên giấy: bằng một ma trận, ở đây chỉ có một hàng là $a$. Vì vậy với điểm $X = (x, y)$, nó cho một con số, gọi là **số đọc (reading)** của nó:

$$
b = a \cdot X = a_1 x + a_2 y
$$

![Một máy ảnh ở rất xa, về phía dưới bên phải, với $a = (2, 1)$. Nó đưa mỗi điểm dọc theo một đường nét đứt tới đường ảnh của nó, và đọc một con số ở đó. Hai điểm $(1, 1)$ và $(0, 3)$ nằm trên cùng một đường nét đứt: cả hai đều có số đọc là 3.](figure:one_camera)

Mọi điểm có cùng một số đọc nằm trên một đường thẳng vuông góc với $a$: một **đường ngắm (line of sight)**. Dọc theo đường này, máy ảnh không phân biệt được điểm này với điểm khác.

Hãy đặt mỗi máy ảnh vào một hàng của ma trận $A$, và các số đọc vào vectơ $b$: các báo cáo nói rằng $AX = b$. Với hai máy ảnh nhìn theo hai hướng khác nhau, $A$ có nghịch đảo, và điểm cần tìm là $A^{-1} b$. Nhưng hiếm khi các máy ảnh lại vừa khéo như vậy.

Thêm máy ảnh thứ ba là thêm phương trình thứ ba, và chỉ cần một chút nhiễu (noise) là không điểm nào khớp với cả ba. Chỉ có một máy ảnh thì lại quá ít phương trình, và cả một đường thẳng gồm toàn những điểm khớp. Trong cả hai trường hợp, $A$ không vuông, và nó không có nghịch đảo.

Mục tiêu của bài này là tự tay dựng ma trận thay chỗ cho nghịch đảo ở nơi không có nghịch đảo: **giả nghịch đảo (pseudo-inverse)** $A^+$. Nó chỉ được tạo từ các máy ảnh, và với mỗi $b$, nó cho một điểm, $A^+ b$. Bạn sẽ biết đó là điểm nào, và vì sao lại là điểm này, dù số phương trình là quá nhiều hay quá ít.

Bạn cần biết [nghịch đảo của ma trận hai hàng](concept:matrix-inverse) của bài *Undoing a Warp*, [bình phương tối thiểu (least squares) và hệ phương trình chuẩn (normal equations)](concept:least-squares) của bài *The Line Nobody Is On*, và [phân tích trị kỳ dị (singular value decomposition)](concept:svd) của bài *Turn, Stretch, Turn*.

Các quy ước sau dùng cho cả bài:

- Vectơ là cột, trong câu thì viết là $(x, y)$. $x$ hướng sang phải và $y$ hướng lên, trong cảnh cũng như trong ảnh.
- Bạn tính bằng tay và gõ đáp án vào một biểu mẫu; mỗi lượt làm bài nhận những máy ảnh khác. Gõ phân số như `7/11` và số thập phân như `0.35`.
