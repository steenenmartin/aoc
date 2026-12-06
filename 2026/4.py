inpt = """rgbrgbrgbr
?rv
o??v???y
??bg?v??
??b?????
???""".splitlines()

inpt = ["".join(inpt)]
colors = ["r", "o",  "y", "g", "b", "v"]


def check(code, candidate):
    if len(code) > len(candidate):
        return False

    for i in range(len(code)):
        c = code[i]
        if c == "?":
            continue
        if c != candidate[i]:
            return False

    return True

sum = 0
for code in inpt:
    for n in range(len(code) + 1):
        attempt = [""] * len(code)
        for i in range(n):
            if code[i] != "?":
                j = 0
                while i + j < len(code):
                    attempt[i + j] = code[i]
                    # check
                    j += n
            else:
                for color in colors:
                    j = 0
                    while i + j < len(code):
                        if code[i + j] not in ("?", color):
                            break
                        attempt[i + j] = color
                        # check
                        j += n
        if  check(code, "".join(attempt)):
            sum += n
            break

print(sum)


