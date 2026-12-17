
def discount(rate):

    def calculate(price):
        return price - (price * rate / 100)

    return calculate

offer = discount(10)

result = offer(1000)

print("Final Price:", result)
