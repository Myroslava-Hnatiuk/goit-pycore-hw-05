
def caching_fibonacci():
    cache = {}

    def fibonacci(n):
        if n <= 0:
            return 0
        if n == 1:
            return 1
        if n in cache:
            return cache[n] # Use cached value if available

        cache[n] = fibonacci(n - 1) + fibonacci(n - 2)
        return cache[n]
    return fibonacci


# Get the cached Fibonacci function
fib = caching_fibonacci()

# Use the cached Fibonacci function to calculate Fibonacci numbers
print(fib(10))  # Output: 55
print(fib(15))  # Output: 610