dictionary = {'banana': 'yellow', 'apple': 'red', 'grape': 'purple', 'cherry': 'crimson'}
by_keys = dict(sorted(dictionary.items()))
by_values = dict(sorted(dictionary.items(), key=lambda item: item[1]))
print("Original dictionary:", dictionary)
print("Sorted by keys:", by_keys)
print("Sorted by values:", by_values)
