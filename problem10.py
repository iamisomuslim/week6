def grade_summary(intlist):
    sorted = intlist.sort()
    sorted.reverse()
    top = sorted[0]
    n = intlist.count(top)
    result = f"Top score: {top} (achieved {n}times \n Sorted: {sorted})"
    return result
print(grade_summary([88, 74, 91, 74, 91, 65]))