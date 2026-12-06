
inpt = """#####
#####
#####
#####
#####"""

m = [[c for c in r] for r in inpt.split("\n")]


def squares(matrix, allow_rotated):
    R = len(matrix)
    C = len(matrix[0])

    squares = []
    for r1 in range(R):
        for c1 in range(C):
            if matrix[r1][c1] != "#":
                continue
            for r2 in range(R):
                for c2 in range(C):
                    if r1 == r2 and c1 == c2:
                        continue

                    dr, dc = r2 - r1, c2 - c1
                    if dr != 0 and dc != 0 and not allow_rotated:
                        continue

                    vertices = sorted(((r1, c1), (r2 + dc, c2 - dr), (r1 + dc, c1 - dr), (r2, c2)))
                    if any(R <= v[0] or v[0] < 0 or C <= v[1] or v[1] < 0 for v in vertices):
                        continue
                    if matrix[r2 + dc][c2 - dr] != "#" or matrix[r1 + dc][c1 - dr] != "#":
                        continue
                    if vertices in squares:
                        continue
                    if matrix[r2][c2] != "#":
                        continue

                    squares.append(sorted(((r1, c1), (r2 + dc, c2 - dr), (r1 + dc, c1 - dr), (r2, c2))))
    return squares


print(len(squares(m, allow_rotated=False)))
print(len(squares(m, allow_rotated=True)))

