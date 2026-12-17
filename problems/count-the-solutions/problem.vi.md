Ba vạch kẻ làn đường lẽ ra phải chụm lại ở một điểm tụ. Ba điểm đo được trong không gian lẽ ra phải xác định đúng một mặt phẳng. Bốn cặp điểm khớp nhau lẽ ra phải xác định đúng một phép biến đổi xạ ảnh (homography). Đằng sau mỗi việc đó là một hệ phương trình tuyến tính nhỏ, và trước khi viết code để giải nó, hãy hỏi một câu: **hệ có bao nhiêu nghiệm?** Không có nghiệm nào, đúng một nghiệm, hay cả một họ nghiệm?

Hãy nhìn ba phương trình theo $x$ và $y$. Mỗi phương trình là một đường thẳng, và một nghiệm là một điểm nằm trên cả ba đường.

![Ba phương trình theo $x$ và $y$ là ba đường thẳng. Chúng có thể có chung một điểm, không có điểm chung nào, hoặc, khi cả ba là cùng một đường, có chung mọi điểm của đường đó.](figure:three_cases)

Vậy đếm số phương trình không trả lời được câu hỏi. Ba phương trình có thể nói cùng một điều hai lần, và khi đó chúng để lại nhiều tự do hơn bạn nghĩ. Hoặc chúng có thể mâu thuẫn nhau, và khi đó không có gì thoả mãn được chúng. Điều quan trọng là có bao nhiêu phương trình **độc lập (independent)**, và phép khử (elimination) là công cụ để tìm ra điều đó.

Bài này thuộc khối bài về hệ phương trình tuyến tính. Bạn cần phép khử của bài *Three Matches, One Affine Map*, cùng các điểm ảnh $(x, y, 1)$ và đường thẳng $(a, b, c)$ của bài *Normals, Areas and Lines Through Points*. Bài này bắt đầu từ chỗ bài *Undoing a Warp* dừng lại. Bài đó đã tìm ra một ma trận đưa một vectơ về 0, nên không có ánh xạ nào dẫn ngược trở lại. Nó để ngỏ hai câu hỏi: một ma trận như vậy làm mất đi bao nhiêu, và điều đó ảnh hưởng thế nào tới nghiệm của một hệ phương trình?

Mọi thứ đều làm bằng tay: bạn gõ các số, vectơ và ma trận vào một biểu mẫu, và mỗi lượt làm bài nhận một bộ số khác. Các số là số nguyên hoặc phân số có mẫu nhỏ. Hãy giữ phân số ở dạng phân số. Bút chì và giấy là đủ.

Vectơ được viết thành cột, và ma trận tác động lên vectơ đứng bên phải nó. Một điểm ảnh là $(x, y)$ với $x$ hướng sang phải và $y$ hướng xuống, như trong một bức ảnh. Không đáp án nào phụ thuộc vào chiều của $y$.
