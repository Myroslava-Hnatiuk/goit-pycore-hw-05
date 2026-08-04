from decimal import Decimal
import re


def generator_numbers(text: str):
    numbers = re.findall(r'\b\d+(?:\.\d+)\b', text) # Find all numbers, including decimals which are separated empty spaces
    for num in numbers:
        yield float(num)

def sum_profit(text: str, func):
    total = Decimal(0)
    for number in func(text):
        total += Decimal(str(number))
    return total  

text = "Загальний дохід працівника складається з декількох частин: 1000.01 як основний дохід, доповнений додатковими надходженнями 27.45 і 324.00 доларів."
total_income = sum_profit(text, generator_numbers)
print(f"Загальний дохід: {total_income}")

