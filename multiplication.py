def mul(num):
    total=1
    for i in num:
        total*=i
    return total

if __name__ == "__main__":
    num=list(map(int,input("Enter numbers into the list: ").split()))
    print(mul(num))