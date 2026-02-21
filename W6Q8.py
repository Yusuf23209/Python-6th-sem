def add_integers(lst):
    total = 0
    for item in lst:
        if isinstance(item, int):
            total += item
    return total

new = ["ashdg",12,"asdsa",11,"safdsg"]
print(add_integers(new))
