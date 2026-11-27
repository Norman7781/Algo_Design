#name - Thant Si Thu Naing
#id - 6611720
#section - 541

N = int(input())
act = []

for _ in range(N):
    s,f = map(int,input().split())
    act.append((s,f))

#start_time
def act_selection(N, act):
    act.sort(key = lambda x:x[0], reverse = True)
    count = 0
    selected = []
    prev_s = float('inf')

    for s, f in act:
        if f < prev_s:
            selected.append((s,f))
            count += 1
            prev_s = s
    print(count)

act_selection(N, act)