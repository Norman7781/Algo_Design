N = int(input())
H = list(map(int, input().split()))

mm = [-1] * N

def frog_jump(i):
    if mm[i] == -1:
        if i == 0:
            mm[i] = 0
        elif i == 1:
            mm[i] = abs(H[1] - H[0])
        else:
            mm[i] = min(frog_jump(i-1) + abs(H[i] - H[i-1]), frog_jump(i-2) + abs(H[i] - H[i-2]))
    return mm[i]

for i in range(N):
    frog_jump(i)

print(mm[N-1])
