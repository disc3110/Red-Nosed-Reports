def is_safe(levels):
    diffs = [levels[i+1] - levels[i] for i in range(len(levels) - 1)]

    # No equal adjacents
    if any(d == 0 for d in diffs):
        return False
    #differences must be between 1 and 3
    if any(abs(d) < 1 or abs(d) > 3 for d in diffs):
        return False

    # all increasing or all decreasing
    increasing = all(d > 0 for d in diffs)
    decreasing = all(d < 0 for d in diffs)

    return increasing or decreasing


safe_count = 0

with open("input.txt", "r") as file:
    for line in file:
        levels = list(map(int, line.strip().split()))
        if is_safe(levels):
            safe_count += 1

print("Safe reports:", safe_count)