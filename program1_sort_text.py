import os

def sort_words(words):
    ukrainian_alphabet = 'абвгґдеєжзиіїйклмнопрстуфхцчшщьюя'
    
    ukr_words = []
    eng_words = []
    
    for word in words:
        clean_word = word.strip('.,!?"\'()').strip()
        if not clean_word:
            continue
        
        first_char = clean_word[0].lower()
        if first_char in ukrainian_alphabet:
            ukr_words.append(clean_word)
        else:
            eng_words.append(clean_word)
            
    ukr_words.sort(key=lambda x: x.lower())
    eng_words.sort(key=lambda x: x.lower())
    
    return ukr_words + eng_words

def main():
    file_path = os.path.join('data', 'text.txt')
    
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            text = f.read()
            
        print("Вхідний текст:")
        print(text)
        
        words = text.split()
        sorted_words = sort_words(words)
        
        print("\nВідсортований список:")
        print(sorted_words)
        
    except FileNotFoundError:
        print(f"Помилка: Файл '{file_path}' не знайдено. Переконайся, що папка data і файл text.txt існують.")

if __name__ == "__main__":
    main()