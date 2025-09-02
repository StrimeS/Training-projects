import json

from datetime import datetime

def create_record(name, progress = 0):
    cur_date = datetime.now().strftime("%d-%m-%Y")
    record = {"Name": name ,
              "Date": cur_date, 
              "Progress": progress}
    
    with open('note.json', 'a',  encoding='utf-8') as n:
        json.dump(record, n)
        n.write('\n')
        
    return main()
        

def show():
    try:
        with open('note.json', 'r', encoding='utf-8') as n:
            print("\nСписок записей:")
            for line in n:
                if line.strip():  # Пропускаем пустые строки
                    record = json.loads(line)
                    print(f"Имя: {record['Name']}")
                    print(f"Дата: {record['Date']}")
                    print(f"Прогресс: {record['Progress']}")
                    print("-" * 30)
                    
    except FileNotFoundError:
        print("Файл не найден. Сначала создайте записи.")
    return main()

def update_progress(choice_records):
    update_json = []
    try:
        with open('note.json', 'r', encoding='utf-8') as n:
            for line in n:
                if line.strip():
                    record = json.loads(line)
                    if record['Name'] == choice_records:
                        record['Progress'] = 1
                    update_json.append(record)
                    
        with open('note.json', 'w', encoding='utf-8') as n:
            for record in update_json:
                json.dump(record,n)
                n.write('\n')
                        
                    
    except FileNotFoundError:
        print("Файл не найден. Сначала создайте записи.")
    return main()
        
def delete_record(choice_records):
    try:
        update_json = []
        
        with open('note.json', 'r', encoding='utf-8') as n:
            for line in n:
                
                if line.strip():
                    record = json.loads(line)
                    if record['Name'] == choice_records:
                        print(f"{choice_records} будет удалена")
                    else:
                        update_json.append(record)
                        
        with open('note.json', 'w', encoding='utf-8') as n:
                for record in update_json:
                    json.dump(record,n)
                    n.write('\n')
        return show()
    except FileNotFoundError:
        print("Сначала создайте записи")
        return main()
        


def main():
    choice = input('Выберите действие(Добавить, показать, удалить, пометить)').strip().lower()
    
    if choice == "добавить":
        name = input("Введите название задачи: ")
        create_record(name)

    if choice == "показать":
        show()
    
    if choice == "пометить":
        choice_records = input('Введите название задачи: ')
        update_progress(choice_records)
    
    if choice == "удалить":
        choice_records = input('Введите название задачи: ')
        delete_record(choice_records)
        
        
        
if __name__ == '__main__':
    main()