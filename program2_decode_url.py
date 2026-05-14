from urllib.parse import unquote
import pyperclip


DEFAULT_URL = "https://uk.wikipedia.org/wiki/%D0%A8%D1%82%D1%83%D1%87%D0%BD%D0%B8%D0%B9_%D1%96%D0%BD%D1%82%D0%B5%D0%BB%D0%B5%D0%BA%D1%82"

def decode_url(encoded_url):
    return unquote(encoded_url, encoding="utf-8")

def main():
    print("Введіть закодоване інтернет-посилання")
    user_input = input("(або просто натисніть Enter для використання прикладу): ")
    
    
    if user_input.strip() == "":
        encoded_url = DEFAULT_URL
    else:
        encoded_url = user_input.strip()
        
    decoded_url = decode_url(encoded_url)
    
    print("-" * 40)
    print("Декодоване посилання:")
    print(decoded_url)
    print("-" * 40)
    
    
    pyperclip.copy(decoded_url)
    print("✅ Посилання успішно скопійовано в буфер обміну!")

if __name__ == "__main__":
    main()