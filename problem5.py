#Linear Search ⭐
def linear_search(lst, target):
    for i in range(len(lst)):
        if  target == lst[i]:
            return i
    return -1
print(linear_search([22, 19, 35, 14, 28], 14))

print(linear_search([22, 19, 35, 14, 28], 99))