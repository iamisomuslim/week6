def col_sum(grid):
    newlist = []
    sum = 0
    for r in range(len(grid)):
        for i in r:
            sum += grid[r][i]
            avg = sum/3
            rounded_avg = round(avg, 1)
            newlist.append(rounded_avg)
    return newlist
list1 = [
    [1,2,3],
    [4,5,6],
    [7,8,9]
]
col_sum(list1)