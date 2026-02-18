words = ["apple", "banana", "cherry", "date", "elderberry"]
x = list(filter(lambda word: len(word) > 5, words))
print(x)