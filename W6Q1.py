def comp_score(a,b,c):
    lar = a
    if lar < b:
        lar = b
        if lar < c:
            lar = c
    elif lar < c:
        lar = c

    return lar


x = int(input("Enter 1st score : "))
y = int(input("Enter 2nd score : "))
z = int(input("Enter 3rd score : "))

print(f"Highest score among {x, y, z} is {comp_score(x,y,z)}")
