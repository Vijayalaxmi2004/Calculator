def add(num):
    total=0
    for i in num:
        total+=i
    return total 

if __name__ == "__main__":
    num=list(map(int,input("Enter numbers into list: ").split()))
    print(add(num))