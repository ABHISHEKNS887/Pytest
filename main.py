def get_weather(value):
    if value > 20:
        return 'Hot'
    else:
        return 'Cold'
    
def add(a, b):
    return a + b

def divide(a, b):
    if b == 0:
        raise ValueError("Cannot divide by Zero")
    return a / b