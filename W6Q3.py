def check_leap(x):
    leap  = False
    if x % 400 == 0 or (x % 100 != 0 and x % 4 == 0):
        leap = True
    return leap

a = int(input("Enter Year : "))
if check_leap(a):
    print(f"Year {a} is a Leap Year")
else:
    print(f"Year {a} is not a Leap Year")
