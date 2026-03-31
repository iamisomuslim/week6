def find_row_with(grid, target):
    for row in grid:
        for i in row:
            if i == target:
                return grid.index(row)
    return -1
            
            
grid = [
    [10, 20, 30],
    [40, 50, 60],
    [70, 80, 90],
]

print(find_row_with(grid, 50))

print(find_row_with(grid, 99))
