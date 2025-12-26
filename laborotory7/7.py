def intersect_intervals(a, b):
    start = max(a[0], b[0])
    end = min(a[1], b[1])
    if start <= end:
        return (start, end)
    return None

print(intersect_intervals((1, 5), (3, 7)))
print(intersect_intervals((1, 2), (3, 4)))
