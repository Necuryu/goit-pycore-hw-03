import re
from typing import Callable 

text = "20.12 or 20.2and 12.28 . 333. and 2.9 or 0.2 and 2 or4.4 and 5.5."


def generate_numbers(text: str):
    # шукаємо число з плаваючою точкою
    pattern = r"(?<!\S)\d+\.\d+(?=\.?(?:\s|$))"
    for match in re.finditer(pattern, text):
        yield float(match.group())


def sum_profit(text: str, func: Callable): # Заномисо у Тотал суму усіх знайденіх чисел 
    total = 0
    for number in func(text):
        total += number
    return total


total_income = sum_profit(text, generate_numbers) # Виклик функції
print(f"Загальна сума: {total_income}") # Загальна сума

