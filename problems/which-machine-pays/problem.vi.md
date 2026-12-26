Trong một khu trò chơi (arcade) có những chiếc máy có cần kéo. Bạn bỏ một đồng xu vào máy rồi kéo cần. Máy trả thưởng thì lần kéo đó **trúng**, máy không trả gì thì lần kéo đó **không trúng**. Các máy trông giống hệt nhau, nhưng có máy trúng thường xuyên hơn máy khác.

![Những gì một người chơi đã thấy đến giờ. Đồng xu đặc là một lần kéo trúng. Đồng xu rỗng là một lần kéo không trúng. Bạn sẽ kéo máy nào tiếp theo?](figure:which_next)

Không ai cho bạn biết máy nào tốt nhất. Bạn chỉ có thể kéo và quan sát. Nhưng máy kém thỉnh thoảng cũng trúng, và máy tốt cũng nhiều lần không trúng. Vậy một lần trúng cho bạn biết điều gì? Ba lần không trúng sau đó cho bạn biết điều gì?

Và đôi khi bạn không được chọn mình sẽ thấy gì. Khu trò chơi có một người trông máy. Người đó mở một máy ra cho bạn nhìn vào trong, và có thể người đó biết nhiều hơn bạn. Điều đó cho bạn biết gì?

Mục tiêu của bài này là từ tất cả những gì bạn đã thấy, tính ra bạn có thể chắc chắn đến đâu về mỗi máy, kể cả khi người khác đã chọn những gì bạn được thấy.

Học tăng cường (reinforcement learning) nói về những người chơi như vậy. Một tác nhân (agent) thử một hành động, xem mình có được thưởng không, rồi phải quyết định thử gì tiếp theo. Bài toán đơn giản nhất thuộc loại này còn được đặt tên theo chính những chiếc máy ấy. Nó gọi là **multi-armed bandit**, nghĩa là "tên cướp nhiều tay". "One-armed bandit" (tên cướp một tay) là tên cũ của loại máy có một cần kéo: cần kéo là cánh tay của nó, và nó lấy tiền của bạn.

Bạn cần biết [xác suất có điều kiện (conditional probability)](concept:conditional-probability) từ *One Token at a Time* và [quy tắc Bayes (Bayes' rule)](concept:bayes-rule) từ *What a Flag Is Worth*. Bạn tính bằng tay, có máy tính bỏ túi thì đỡ công hơn, rồi gõ các con số vào một biểu mẫu. Mỗi lượt làm bài nhận những con số khác.

Một xác suất là một số từ 0 đến 1. Gõ phân số như `3/20`. Số thập phân cũng được, nếu đúng đến bốn chữ số thập phân.
