import sys

buttons = "[9] [*9] [/2] [1->9] [oct] [bksp]".replace("[", "").replace("]", "").split()

def press(button, display: str, max_digits=0):
    d = display
    if button.startswith("*"):
        display = str(int(display) * int(button[1:]))
    elif button.startswith("/"):
        display = str(int(display) // int(button[1:]))
    elif "->" in button:
        a, b = button.split("->")
        display = display.replace(a, b)
    elif button == "oct":
        display = str(int("".join(c for c in oct(int(display)) if c.isdigit())))
    elif button == "bksp":
        if len(display) == 1:
            display = "0"
        else:
            display = display[:-1]
    else:
        display += button
        display = str(int(display))
    if max_digits > 0 and len(display) > max_digits:
        return d
    return display

def all_outputs(display, max_digits, seen=None):
    if seen is None:
        seen = set()
    if display in seen:
        return seen
    seen.add(display)
    for button in buttons:
        all_outputs(press(button, display, max_digits), max_digits, seen)
    return seen

sys.setrecursionlimit(100_000)
outputs = all_outputs("0", max_digits=4)
print(sum(map(int, outputs)), sorted(outputs, key=int))
