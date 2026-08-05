from decimal import Decimal
import re


def generator_numbers(text: str):
    numbers = re.findall(r'\b\d+(?:\.\d+)\b', text) # Find all numbers, including decimals which are separated empty spaces
    for num in numbers:
        yield Decimal(str(num))

def sum_profit(text: str, func):
    total = Decimal(0)
    for number in func(text):
        total += Decimal(str(number))
    return total  

text = "Total income: 1000.01 as the main income, supplemented by additional revenues of 27.45 and 324.00 dollars."
total_income = sum_profit(text, generator_numbers)
print(f"Total income: {total_income}")

