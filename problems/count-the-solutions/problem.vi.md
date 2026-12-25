Ba vạch kẻ làn đường lẽ ra phải chụm lại ở một điểm tụ. Ba điểm đo được trong không gian lẽ ra phải xác định đúng một mặt phẳng. Bốn cặp điểm khớp nhau lẽ ra phải xác định đúng một phép biến đổi xạ ảnh (homography). Đằng sau mỗi việc đó là một hệ phương trình tuyến tính nhỏ, và trước khi viết code để giải nó, hãy hỏi một câu: **hệ có bao nhiêu nghiệm?** Không có nghiệm nào, đúng một nghiệm, hay cả một họ nghiệm?

Hãy nhìn ba phương trình theo $x$ và $y$. Mỗi phương trình là một đường thẳng, và một nghiệm là một điểm nằm trên cả ba đường.

![Ba phương trình theo $x$ và $y$ là ba đường thẳng. Chúng có thể có chung một điểm, không có điểm chung nào, hoặc, khi cả ba là cùng một đường, có chung mọi điểm của đường đó.](figure:three_cases)

Vậy chỉ đếm số phương trình thì chưa trả lời được câu hỏi. Có thể một phương trình chỉ lặp lại điều các phương trình khác đã nói, và khi đó hệ còn nhiều tự do hơn bạn tưởng. Cũng có thể nó mâu thuẫn với chúng, và khi đó không gì thoả mãn được tất cả. Mục tiêu của bài này là tìm ra mỗi phương trình đem lại gì: một điều mới, không gì cả, hay một mâu thuẫn. Nhờ đó bạn biết hệ có nghiệm hay không, và nghiệm mà code của bạn trả về có phải là nghiệm duy nhất không.

Bạn cần [phép khử (elimination)](concept:gaussian-elimination) của bài *Three Matches, One Affine Map*. Bạn cũng cần biết cách viết điểm ảnh thành $(x, y, 1)$, tức [toạ độ thuần nhất (homogeneous coordinates)](concept:homogeneous-coordinates), và cách viết đường thẳng thành $(a, b, c)$, như trong bài *Normals, Areas and Lines Through Points*.

Bạn làm bằng tay: gõ các số, vectơ và ma trận vào một biểu mẫu, và mỗi lượt làm bài nhận một bộ số khác. Đó là các số nguyên hoặc phân số có mẫu nhỏ. Hãy giữ phân số ở dạng phân số.

Vectơ được viết thành cột, và ma trận tác động lên vectơ đứng bên phải nó. Một điểm ảnh là $(x, y)$ với $x$ hướng sang phải và $y$ hướng xuống, như trong một bức ảnh. Không đáp án nào phụ thuộc vào chiều của $y$.
