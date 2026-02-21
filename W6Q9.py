def is_consecutive(lst):
    if len(lst) != len(set(lst)):
        return False
    
    lst_sorted = sorted(lst)
    
    for i in range(len(lst_sorted) - 1):
        if lst_sorted[i] + 1 != lst_sorted[i + 1]:
            return False
    return True

print(is_consecutive([4, 2, 3, 5]))

print(is_consecutive([1, 2, 2, 3]))
