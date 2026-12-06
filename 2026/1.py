
inpt = """57
57
55
57
76
78
57
45
43
78
43
76
43
78
57
45
57
76
43
43
76"""

def counts(arr):
    counts = {}
    for x in arr:
        counts[x] = counts.get(x, 0) + 1
    return counts

cnts = sorted([(k, v) for k, v in counts(list(map(int, inpt.split("\n")))).items()], key=lambda x: x[1], reverse=True)
print(cnts[0][0]*cnts[1][0]*cnts[2][0])


cnts = sorted([(k, v) for k, v in counts(list(map(int, inpt.split("\n")))).items()], key=lambda x: x[1])
print(cnts[0][0]*cnts[1][0]*cnts[2][0])
