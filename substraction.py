def sub(num):
    if num==0:
        return 0
    substract=num[0]
    for i in num[1:]:
        substract-=i
    return substract

if __name__ == "__main__":
    num=list(map(int,input("Enter numbers into list :").split()))
    print(sub(num))