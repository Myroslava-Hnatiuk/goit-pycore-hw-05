
from collections import defaultdict

def caching_fibonacci():
    cache = {}

    def fibonacci(n):
        if n not in cache:
            if n <= 0:
                cache[0] = 0
            elif n == 1:
                cache[1] = 1
            else:
                cache[n] = fibonacci(n - 1) + fibonacci(n - 2)
            print(cache)
        return cache[n]

    return fibonacci


fib = caching_fibonacci()

print(fib(5))