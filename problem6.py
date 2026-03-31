#Row Sums of a 2D List ⭐⭐
def row_sums(list2d):
    result = []
    for row in list2d:
        total = 0
        for item in row:
            total +=item
        result.append(total)
    return result
        

print(row_sums([[10, 20, 30], [5, 15, 25], [8, 12, 4]]))