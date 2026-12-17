def welcome(func):
    def wrapper():
        print("Welcome!")
        func()
    return wrapper

@welcome
def login():
    print("Login Successful")

login()