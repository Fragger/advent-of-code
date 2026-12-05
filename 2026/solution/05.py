import sys
from collections import deque

with open(sys.argv[1] if len(sys.argv) > 1 else "../input/05") as f:
    buttons = [button[1:-1] for button in f.read().split()]


def press_button(number, button):
    if button.startswith("*"):
        return number * int(button[1:])
    if button.startswith("/"):
        return number // int(button[1:])
    if "->" in button:
        return int(str(number).replace(*button.split("->")))
    if button == "oct":
        return int(oct(number)[2:])
    if button == "bksp":
        return number // 10
    return number * 10 + int(button)


queue = deque([(0, 0)])
p1nums = set()
p2nums = set()
while queue:
    presses, number = queue.popleft()
    if number not in p2nums:
        if presses <= 3:
            p1nums.add(number)
        p2nums.add(number)
        for button in buttons:
            next_num = press_button(number, button)
            if next_num <= 9999:
                queue.append((presses + 1, next_num))

print(sum(p1nums))
print(sum(p2nums))
