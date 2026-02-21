def N_o_D(x):
    num = None
    d1 = [1,3,5,7,8,10,12]
    d0 = [4,6,9,11]

    if x in d1:
        num = 31
    elif x in d0:
        num = 30
    elif x == 2:
        num = 28
    return num

a = int(input("Enter Month (1 for Jan ... 12 for Dec) : "))
print(N_o_D(a))
