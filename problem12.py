def grid_report(grid, target):
    new_list = []
    for row in grid:
        row.sort()
        for i in row:
            new_list.append(i)
    new_list.sort()
    index = -1
    for r in range(len(new_list)):
        if new_list[r] == target:
            index = r
            break
    n = new_list.count(target)
    result = f" Sorted grid : {grid} \n All values  : {new_list} \n Target {target}  : index {index} in flat list, appears {n} time(s)"
    return result
grid = [
    [28, 22, 25],
    [23, 19, 21],
    [35, 30, 28],
]
print(grid_report(grid, 28))

grid2 = [
    [14, 9, 11],
    [6, 8, 7],
]

print(grid_report(grid2, 99))