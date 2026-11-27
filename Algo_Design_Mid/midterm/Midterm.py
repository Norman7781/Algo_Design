N, s = map(int,input("Enter applicant number and score: ").split())
d = []
r = []


for i in range(N):
    di, ri = map(int, input("Enter unique id and rate: ").split())
    d.append(di)
    r.append(ri)

ansMemo = []

score = 0
for i in range(N):
    for j in range(N):
        score += r[j]
    score -= r[i]
    if score >= s:
        new = []
        for e in range(N):
            new.append(e+1)
        new.pop(i)
        if new in ansMemo:
            continue
        else:
            ansMemo.append(new)

for i in range(len(ansMemo)):
    print(*ansMemo[i])