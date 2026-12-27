from datetime import datetime


def get_days_from_today(date_str):  #Функція яка розраховує проміжок між 2 датами =
    try:
       date_object = datetime.strptime(date_str, "%Y-%m-%d") #Перевірка на правильність дати
       date_num = datetime.now() - date_object #Вирахування кількості днів 
       return date_num.days #Повертає кількість днів
    except ValueError:
        return "Невірний формат дати. Будь ласка, використовуйте формат 'YYYY-MM-DD'."


       

print(get_days_from_today("2027-12-31")) # Вiрна дата
print(get_days_from_today("2021-10-09")) # Вiрна дата
print(get_days_from_today("20-02-3000"))  # Невірна дата





