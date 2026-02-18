num = [12, 15, 18, 20, 24, 30]
x = list(filter(lambda num: num % 5 == 0, num))
y = list(map(lambda x: x + 3, x))
print(y)