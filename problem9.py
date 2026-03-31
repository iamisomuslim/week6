#Linear Search in a 2D List ⭐⭐
def search_2d(grid, target):
    for r in range(len(grid)):
        if r == target:
            return 