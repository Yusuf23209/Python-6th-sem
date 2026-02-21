def comp_probes(a,b,c):
    sm = a
    if sm > b:
        sm = b
        if sm > c:
            sm = c
    elif sm > c:
        sm = c

    return sm


x = float(input("Enter 1st reading : "))
y = float(input("Enter 2nd reading : "))
z = float(input("Enter 3rd reading : "))

print(f"lowest reading  among {x, y, z} is {comp_probes(x,y,z)}")
