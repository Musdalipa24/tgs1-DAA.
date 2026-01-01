items = [
    ("P", 2, 10), ("Q", 3, 15), ("R", 4, 22), ("S", 5, 28),
    ("T", 6, 32), ("U", 1, 7), ("V", 3, 17),
    ("W", 4, 24), ("X", 2, 12), ("Y", 5, 30)
]

capacity = 16
n = len(items)

dp = [[0] * (capacity + 1) for _ in range(n + 1)]

for i in range(1, n + 1):
    w = items[i - 1][1]
    v = items[i - 1][2]
    for c in range(capacity + 1):
        if w <= c:
            dp[i][c] = max(dp[i - 1][c], dp[i - 1][c - w] + v)
        else:
            dp[i][c] = dp[i - 1][c]

# Backtracking untuk item terpilih
c = capacity
selected_items = []

for i in range(n, 0, -1):
    if dp[i][c] != dp[i - 1][c]:
        selected_items.append(items[i - 1][0])
        c -= items[i - 1][1]

selected_items.reverse()

total_weight = sum(item[1] for item in items if item[0] in selected_items)

print("Nilai maksimum:", dp[n][capacity])
print("Item terpilih:", selected_items)
print("Total berat:", total_weight)
