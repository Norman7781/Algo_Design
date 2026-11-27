items_list = sorted(range(items), key=lambda i: v[i] / w[i], reverse=True)

remaining = C
total_value = 0.0
for i in items_list:
    if remaining <= 0:
        break
    if w[i] <= remaining:
        total_value += v[i]
        remaining -= w[i]
    else:
        total_value += v[i] * (remaining / w[i])
        remaining = 0

print(f"{total_value:.2f}")