import json

students_data = {
    "Мишенюк": ["Олег", "Вадмович", 2006],
    "Шевченко": ["Тарас", "Григорович", 1814],
    "Косач": ["Лариса", "Петрівна", 1871],
    "Франко": ["Іван", "Якович", 1856],
    "Коцюбинський": ["Михайло", "Михайлович", 1864],
    "Довженко": ["Олександр", "Петрович", 1894],
    "Стус": ["Василь", "Семенович", 1938],
    "Костенко": ["Ліна", "Василівна", 1930],
    "Симоненко": ["Василь", "Андрійович", 1935],
    "Забужко": ["Оксана", "Стефанівна", 1960]
}

def main():
    
    with open('students.json', 'w', encoding='utf-8') as f:
        json.dump(students_data, f, ensure_ascii=False, indent=4)


    print("Записи з JSON-файлу:")
    with open('students.json', 'r', encoding='utf-8') as f:
        loaded_data = json.load(f)
        for last_name, info in loaded_data.items():
            print(f"{last_name} {info[0]} {info[1]}, рік народження: {info[2]}")

if __name__ == "__main__":
    main()