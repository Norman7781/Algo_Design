# name - Thant Si Thu Naing
# section - 541
# ID - 6611720

H, T = map(int, input().split())
obstacle_map = [list(map(int, input().split())) for _ in range(T)]

def findStart(H, T, obstacle_map):
    # Try each starting height (column index)
    for start in range(H):
        if obstacle_map[0][start] == 1:
            continue

        # reachable[h] == True if height h is reachable at current time
        reachable = [False] * H
        reachable[start] = True
        possible = True

        for t in range(1, T):
            nxt = [False] * H
            for h in range(H):
                if not reachable[h]:
                    continue
                
                if obstacle_map[t][h] == 0: # stay
                    nxt[h] = True
                
                if h > 0 and obstacle_map[t][h - 1] == 0: # up
                    nxt[h - 1] = True
                
                if h < H - 1 and obstacle_map[t][h + 1] == 0: # down
                    nxt[h + 1] = True
            if not any(nxt):  # dead end at time t
                possible = False
                break
            reachable = nxt

        if possible:
            return start + 1  # 1-based index as before
    return -1

print(findStart(H, T, obstacle_map))


