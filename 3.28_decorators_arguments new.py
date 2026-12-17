def message(text):
    def decorator(func):
        def wrapper():
            print(text)
            func()
        return wrapper
    return decorator

@message("Hello Student")
def college():
    print("Welcome to College")

college()