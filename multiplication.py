def mul(num):
    total=1
    for i in num:
        total*=i
    return total
num=list(map(int,input("Enter numbers into the list: ").split()))
print(mul(num))