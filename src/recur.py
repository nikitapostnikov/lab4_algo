from .errors import RecursiveInputError


def fibonacci(n:int):
    if n<0:
        raise RecursiveInputError("Fibonacci index cannot be negative")
    if n <= 0:
        return 0
    elif n==1:
        return 1
    else:
        return fibonacci(n-1) + fibonacci(n-2)

def fast_power(x:int,n:int):
    if n<0:
        return 1/fast_power(x,-n)
    if n==0:
        return 1
    elif n%2==0:
        return fast_power(x,n//2)**2
    else:
        return x*fast_power(x,n-1)


def fibonacci_iter(n:int):
    if n < 0:
        raise RecursiveInputError("Fibonacci index cannot be negative")
    a, b = 0, 1
    for _ in range(n):
        a, b = b, a + b
    return a

def fast_power_iter(x:float,n:int):
    if n < 0:
        return 1 / fast_power_iter(x, -n)
    result = 1
    base = x
    while n > 0:
        if n % 2 == 1:
            result *= base
        base *= base
        n //= 2
    return result
    