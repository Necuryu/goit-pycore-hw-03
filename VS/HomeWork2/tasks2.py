with open("cats_file.txt", "w", encoding="UTF-8") as file:
    file.write("60b90c1c13067a15887e1ae1,Tayson,3\n")
    file.write("60b90c2413067a15887e1ae2,Vika,1\n")
    file.write("60b90c2e13067a15887e1ae3,Barsik,2\n")
    file.write("60b90c3b13067a15887e1ae4,Simon,12\n")
    file.write("60b90c4613067a15887e1ae5,Tessi,5\n")


def get_cats_info(path):
    cats_info = [] #Пустий список для збереженя
    try:
        with open(path, "r", encoding="UTF_8") as file:
            for line in file:
                parts = line.strip().split(",")
                cats_info.append({      #Додаємо словник до списку
                    "id":parts[0],
                    "name":parts[1],
                    "age":int(parts[2])
                })
    except FileNotFoundError: # Якщо файл не знайдено
        print("Файл не знайдено")
    except ValueError: # Якщо недопустимий формат
        print("Недопустимий формат у файлі.")
    return cats_info


cats_info = get_cats_info("cats_file.txt") # Правильний шлях
for cat in cats_info: 
    print(f"ID: {cat['id']}, Name: {cat['name']}, Age: {cat['age']}")

cats_info = get_cats_info("cat_file.txt") # Помилка у шляху
for cat in cats_info:
    print(f"ID: {cat['id']}, Name: {cat['name']}, Age: {cat['age']}")

cats_info = get_cats_info("") # Немає шляху до файлу
for cat in cats_info:
    print(f"ID: {cat['id']}, Name: {cat['name']}, Age: {cat['age']}")