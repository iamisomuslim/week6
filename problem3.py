#Count and Locate a Value ⭐
def find_value_info(list, target):
    if target in list:
        num = list.count(target)
        num2 = list.index(target)
        return  num, num2
    return (0, -1)

print(find_value_info([18, 22, 18, 30, 22, 18, 25], 18))

print(find_value_info([5, 10, 15, 20], 99))