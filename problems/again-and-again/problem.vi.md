Một bộ theo dõi (tracker) bám theo một chiếc xe trong video, rồi chiếc xe đi khuất sau một trụ bê tông. Cho tới khi bộ phát hiện (detector) thấy lại chiếc xe, bộ theo dõi chỉ có thể dự đoán. Một ma trận đưa vị trí và vận tốc của xe từ khung hình này sang khung hình kế tiếp, và cứ thêm một khung hình thì lại áp dụng chính ma trận đó thêm một lần. Phép làm mờ (blur) cũng vậy: mỗi lượt làm mờ là một ma trận, và muốn mờ hơn thì cứ lặp lại đúng lượt đó, hết lần này đến lần khác.

Vì vậy, thị giác máy tính thường cần $A^n x$: một ánh xạ (map) $A$, áp dụng $n$ lần lên vectơ $x$. Bạn có thể nhân $n$ lần, nhưng khi đó bạn chỉ biết được một vectơ, ngoài ra không biết gì thêm. Dự đoán có dừng lại ở đâu không? Chi tiết của ảnh có mất dần không, và mất nhanh đến mức nào?

![Một điểm $x$ đi qua cùng một ánh xạ $A$, ba lần. Các điểm đen đi theo một đường cong. Thay vào đó, hãy nhìn các phần của chúng dọc theo hai vectơ riêng: các chấm xanh dương dọc theo $v_1$, và các đoạn cam nét đứt dọc theo $v_2$.](figure:again_and_again)

Mục tiêu của bài này là nói được một ánh xạ làm gì khi nó được áp dụng nhiều lần liên tiếp, mà không phải nhân đi nhân lại: sau một số bước bất kỳ thì vectơ ở đâu, và về lâu dài thì nó còn lại gì. Các vectơ riêng của ánh xạ giúp bạn làm được điều đó.

Bạn cần biết [trị riêng và vectơ riêng (eigenvalue, eigenvector)](concept:eigenvalues-and-eigenvectors) của một ma trận nhỏ, như trong *Directions That Stay*, và [toạ độ trong một cơ sở](concept:basis-and-dimension), tính được nhờ [nghịch đảo (inverse)](concept:matrix-inverse) của ma trận cơ sở, như trong *Same Map, Other Axes*. Bạn gõ các số, vectơ và ma trận vào một biểu mẫu, và mỗi lượt làm bài nhận một bộ số khác.

Vectơ là vectơ cột, và ma trận tác động lên vectơ đứng bên phải nó. Nhiều đáp án là luỹ thừa của phân số. Bạn không phải nhân chúng ra: mỗi ô có thể là một biểu thức với `+ - * / ^`, chẳng hạn `2/3` hoặc `5*(3/7)^4`.
