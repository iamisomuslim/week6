#Access a 2D Grid Element ⭐
def get_reading(grid,row,col):
    return grid[row][col]
grid = [
    [22, 25, 27],
    [19, 21, 23],
    [28, 31, 35]
]
print(get_reading(grid, 0, 2))
