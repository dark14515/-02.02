num = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
x = list(map(lambda y: y + 10 if y % 2 != 0 else y, num))
print(x)