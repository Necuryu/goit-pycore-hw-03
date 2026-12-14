from datetime import datetime


def get_days_from_today(date_str):  #Функція яка розраховує проміжок між 2 датами =
    date_now = datetime.now()
    
    date_str = datetime.strptime(date_str, "%Y-%m-%d",) #Перетворення date_str у дату у форматі вказіного у strptime %y - %m - %d
    days_num = date_now.toordinal() - date_str.toordinal()
    return days_num

while True: # цикл який дозволяє при помилці почати код знову без виліту з програми
    date_str = input("Print data (PPPP-MM-DD)")
    try: # блок в якому вказуємо де може трапитись помилка 
        print(f"Пройшло: {get_days_from_today(date_str)} Дiб")
        break
    except ValueError: # викликаеться помилка якщо вказали  0 або букву чи ввели дату не по регламенту
        print("Неверная дата")
    except Exception: # Викликаеться на випадок якщо трапилась іньша помилка яку не було зазначено 
        print("Неизвестная ошибка")