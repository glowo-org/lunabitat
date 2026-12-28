## Hỏi từng từ một

Đừng nhìn cả đoạn văn. Hãy nhìn một từ, và hỏi một câu chỉ có thể trả lời "có" hoặc "không": đây có phải là một từ bị che không có manh mối không?

Với một từ ở giữa, phải có ba từ bị che: chính từ đó và hai từ bên cạnh. Việc che các từ là độc lập (independent), nên xác suất của câu trả lời "có" là

$$
{{ show.c }} \cdot {{ show.c }} \cdot {{ show.c }} = {{ show.mid }}
$$

Ở hai đầu, chỉ cần hai từ bị che: ${{ show.c }} \cdot {{ show.c }} = {{ show.end }}$.

Bây giờ hãy đếm 1 cho câu trả lời "có" và 0 cho câu trả lời "không". Trong rất nhiều đoạn văn, tỉ lệ đoạn văn mà một từ ở giữa nhận số 1 là {{ show.mid }}. Vậy trung bình, từ đó góp {{ show.mid }} vào tổng. Đoạn văn của bạn có {{ show.inner }} từ ở giữa và 2 từ ở hai đầu:

$$
{{ show.inner }} \cdot {{ show.mid }} + 2 \cdot {{ show.end }} = {{ show.no_clue }}
$$

Trung bình, chương trình của bạn che {{ show.hidden }} từ trong một đoạn văn, và {{ show.no_clue }} từ trong số đó không có manh mối.

## Nhưng các câu trả lời phụ thuộc vào nhau

Mỗi từ bị che độc lập với các từ khác. Nhưng câu trả lời của hai từ cạnh nhau thì không độc lập: nếu từ thứ 4 bị che và không có manh mối, thì từ thứ 5 chắc chắn cũng bị che. Vậy bạn có còn được cộng các trung bình của chúng không?

![Mười đoạn văn mà chương trình của bạn có thể tạo ra. Xanh lá: từ bị che không có manh mối. Bên phải là số từ như vậy trong mỗi đoạn văn, bên dưới là số từ như vậy ở mỗi vị trí.](figure:rows_and_columns)

Hãy đếm các ô xanh lá theo từng hàng, với các số ở bên phải. Hoặc đếm theo từng cột, với các số ở bên dưới. Vẫn là những ô đó, nên cả hai tổng đều là {{ show.green }}.

Bây giờ hãy chia cho {{ show.texts }} đoạn văn. Các số ở bên phải cho số ô xanh lá trung bình của một đoạn văn. Mỗi số ở bên dưới cho tỉ lệ đoạn văn mà từ ở vị trí đó nhận câu trả lời "có". Vậy số ô xanh lá trung bình là tổng của các tỉ lệ này, mỗi vị trí một tỉ lệ. Các câu trả lời phụ thuộc vào nhau, nhưng điều đó không ảnh hưởng gì.

Khi có ngày càng nhiều đoạn văn, mỗi tỉ lệ ổn định ở xác suất của câu trả lời "có" cho từ của nó. Vậy số ô xanh lá trung bình ổn định ở tổng của các xác suất này.

**Có thể cộng các trung bình với nhau, kể cả khi các đại lượng phụ thuộc vào nhau.** Hãy viết $E[A]$ cho trung bình của một số $A$ do ngẫu nhiên quyết định. Khi đó, với hai số bất kỳ như vậy,

$$
E[A + B] = E[A] + E[B]
$$

Lỗi hay gặp là coi mọi từ như nhau: ${{ words }} \cdot {{ show.mid }} = {{ show.all_mid }}$. Như vậy là quên rằng hai từ ở hai đầu chỉ cần một từ bên cạnh bị che.

## Tiếp theo

Một từ bị che không có manh mối đã khó. Khi nhiều từ bị che đứng liền nhau thì còn khó hơn: từ gần nhất còn nhìn thấy lại ở xa.
