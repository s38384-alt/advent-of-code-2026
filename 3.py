with open("input.txt") as f:
    lines = [line.strip() for line in f if line.strip()]

points = {
    (r, c)
    for r, row in enumerate(lines)
    for c, ch in enumerate(row)
    if ch == '#'
}

part1 = 0
part2 = 0

for r1, c1 in points:
    for r2, c2 in points:
        dr = r2 - r1
        dc = c2 - c1

        if dr >= 0 and dc > 0:
            p3 = (r2 + dc, c2 - dr)
            p4 = (r1 + dc, c1 - dr)
            
            if p3 in points and p4 in points:
                if dr == 0:
                    part1 += 1
                part2 += 1

print(f"Part 1: {part1}")
print(f"Part 2: {part2}")
