#Return Min and Max as a Tuple ⭐
def min_max_tuple(numbers):
    numbers.sort()
    return numbers[0], numbers[-1]
print(min_max_tuple([22, 19, 35, 14, 28]))
print(min_max_tuple([100, 50, 75]))