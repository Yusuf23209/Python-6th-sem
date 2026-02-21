def check_leap(x):
    leap  = False
    if x % 400 == 0 or (x % 100 != 0 and x % 4 == 0):
        leap = True
    return leap

def N_o_D(x,y):
    num = None
    d1 = [1,3,5,7,8,10,12]
    d0 = [4,6,9,11]

    if x in d1:
        num = 31
    elif x in d0:
        num = 30
    elif x == 2:
        if check_leap(y):
            num = 29
        else:
            num = 28
    return num

a = int(input("Enter Month (1 for Jan ... 12 for Dec) : "))
b = int(input("Enter Year : "))
print(N_o_D(a,b))
