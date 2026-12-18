"""Which shapes an opening gives back unchanged."""
KIND = "multi"
SECONDS = 25
COMPOSER = "Opus 5.5"
REVIEWER = "Opus 5.5"

ASK = {
    "en": "You open a mask with a $5 \\times 5$ square. Which shapes, each alone in the middle, come back exactly as they were? Tick all.",
    "vi": "Bạn mở (opening) một mask bằng hình vuông $5 \\times 5$. Hình nào, đứng một mình ở giữa, trở lại y như cũ? Chọn tất cả.",
}
RIGHT = [
    {"en": "a solid $5 \\times 5$ square", "vi": "hình vuông đặc $5 \\times 5$"},
    {"en": "a solid $6 \\times 20$ rectangle", "vi": "hình chữ nhật đặc $6 \\times 20$"},
]
WRONG = [
    ({"en": "a solid $4 \\times 40$ bar", "vi": "thanh đặc $4 \\times 40$"}, {"en": "The $4 \\times 40$ bar: long does not help, the square must fit, and 4 is less than 5.", "vi": "Thanh $4 \\times 40$: dài cũng không giúp gì, hình vuông phải lọt vào, mà 4 nhỏ hơn 5."}),
    ({"en": "a $9 \\times 9$ square with one extra pixel on its edge", "vi": "hình vuông $9 \\times 9$ có thêm một điểm ở cạnh"}, {"en": "The extra pixel goes: no $5 \\times 5$ square inside the shape covers it.", "vi": "Điểm thừa mất đi: không hình vuông $5 \\times 5$ nào nằm trong hình mà phủ được nó."}),
    ({"en": "a square of side 15 turned by $45^\\circ$", "vi": "hình vuông cạnh 15 xoay $45^\\circ$"}, {"en": "The turned square loses its tips: an upright $5 \\times 5$ square does not fit into them.", "vi": "Hình vuông xoay mất các đỉnh nhọn: hình vuông $5 \\times 5$ nằm thẳng không lọt vào đó được."}),
]
WHY = {
    "en": "An opening keeps exactly the pixels you can cover with the square while it stays inside the shape.",
    "vi": "Phép mở giữ lại đúng những điểm mà hình vuông phủ được khi nó vẫn nằm trọn trong hình.",
}
