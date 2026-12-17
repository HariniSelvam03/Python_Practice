from functools import reduce

prices = [100, 200, 300, 400]

new_prices = list(map(lambda x: x + 10, prices))
print("Map:", new_prices)

high_prices = list(filter(lambda x: x > 200, prices))
print("Filter:", high_prices)

total = reduce(lambda x, y: x + y, prices)
print("Reduce:", total)