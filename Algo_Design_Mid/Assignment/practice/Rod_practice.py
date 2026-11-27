#6611201
#Aung Kaung Myat 
#543

# Memoization
 
n = int(input())

T = list(map(int, input().split()))
 
max_num = [-1] * (n + 1)
 
def maximumTrees(i,T) :

    # Return save answer 

    if max_num[i] != -1 :

        return max_num[i]
 
    # At minimum, tree i is visible by itself

    v = 1
 
     # Check all trees before tree i

    for j in range(i) :

        if T[j] < T[i] :

            v = max(v, maximumTrees(j, T)+1)
 
    max_num[i] = v

    return v
 
answer = 0
 
# Try every tree as the final visible tree

for i in range(n):

    answer = max(answer, maximumTrees(i, T))
 
print("Maximum number of trees: ", answer)
 
