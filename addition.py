def add(num):
    total=0
    for i in num:
        total+=i
    return total 
num=list(map(int,input("Enter numbers into list: ").split()))
print(add(num))