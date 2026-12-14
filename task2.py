import random






def get_ticeket_numbers(min_num, max_num, quantity):
    if 1 <= min_num <= max_num <= 1000 and 1 <=quantity <= max_num - min_num +1: # Якщо всі зміні задовольняють тоді ми повертаємо return з унікальними упорядкованими числами
        numbers = random.sample(range(min_num, max_num + 1), quantity) # дає нам числа які були вибрані рандомно від мін до мах
        return sorted(numbers) # Повертає нам числа з функції які були згенеровані 
    else:
        return [] #повертає пустий список якщо параметри не задовільні 
 


print(get_ticeket_numbers(1,56,5))