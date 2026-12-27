with open("file_path.txt", "w", encoding="UTF-8") as file:
    file.write("Alex Korp,3000\n")
    file.write("Nikita Borisenko,2000\n")
    file.write("Sitarama Raju,1000\n")

def calculate_salary_stats(file_path):
    total = 0 #Загальна сума
    count = 0 #Кількість рядків 
    try:
        with open(file_path, "r", encoding="UTF-8") as file:
            for line in file:
                name, salary = line.strip().split(",")
                salary = float(salary)
                total+= salary # Підрахунок загальної суми
                count += 1 # Підрахунок кількості рядків у файлі
            average = total / count if count > 0 else 0
        return total, average

    except FileNotFoundError: # Викликається якщо файла нема або шлях до файла неправильний
        print("Файл не знайдено")
        return 0, 0
    except ValueError: # Викликається яещо є недопустимий формат даних
        print("Недопустимий формат у файлі")
        return 0, 0

total, average = calculate_salary_stats("file_path.txt") #Виклик з правильним шляхом до файлу
print(f"Загальна сума заробітної плати: {total}, Середня заробітна плата: {average}")  \

total, average = calculate_salary_stats("Open_path.txt") # Невірний шлях до файлу
print(f"Загальна сума заробітної плати: {total}, Середня заробітна плата: {average}")  

total, average = calculate_salary_stats("") # Порожній шлях до файлу
print(f"Загальна сума заробітної плати: {total}, Середня заробітна плата: {average}")       