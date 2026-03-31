#Reverse In Place and Report ⭐⭐
def reverse_and_first(items):
    items.reverse()
    el1 = items[0]
    return (items, el1)
print(reverse_and_first([3, 8, 1, 6, 4]))