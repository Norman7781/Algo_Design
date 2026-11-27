#6611201 
#Aung Kaung myat 
#543

def balance_split(num, current=1):
    if current >= 2**num:
        return
    print(f"{current:0{num}b}")
    balance_split(num, current + 1)

n = int(input("Enter the number of balances: "))
balance_split(n)