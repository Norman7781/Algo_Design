#name - Thant Si Thu Naing
#id - 6611720
#section - 541

N = int(input())
act = []

for _ in range(N):
    s,f = map(int,input().split())
    act.append((s,f))

#print(act)

#end_time
def actSelect(N, act):
    act.sort(key = lambda x:x[1])
    selected = []
    count = 0
    prev_f = -1
    for s, f in act:
        if s > prev_f:
            selected.append((s, f))
            count += 1
            prev_f = f
    print(count)

actSelect(N, act)
