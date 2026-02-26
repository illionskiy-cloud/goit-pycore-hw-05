# Декоратор для обробки помилок
def input_error(func):
    def inner(*args, **kwargs):
        try:
            return func(*args, **kwargs)
        # Помилка при наданні неправильної кількості елементів
        except (ValueError, TypeError):
            return "Give me name and phone please."
        # Помилка, якщо контакту не існує
        except KeyError:
            return f'No contact with name {args[0]}'

    return inner


# Функція, яка розбиратиме введений користувачем рядок на команду та її аргументи
def parse_input(user_input):
    cmd, *args = user_input.split()
    cmd = cmd.strip().lower()
    return (cmd, args)

# Додавання контакту
@input_error
def add_contact(args, contact):
    name, phone = args
    contact[name] = phone
    return "Contact added."

# Зміна номера контакту
@input_error
def change_contact(args, contact):
    name, phone = args
    if name in contact:
        contact[name] = phone
        return 'Contact updated'
    else:
        return f'No contact with name "{name}"'

# Показати номер контакта
@input_error
def show_phone(args, contact):
    name = args[0]
    return contact[name]

# Показати всі контакти
def show_all(args, contact):
    return contact
# Словник команда: функція
commands = {
    'add': add_contact, 
    'change': change_contact,
    'phone': show_phone,
    'all': show_all
    }

# основна функція
def main():
    contacts = {}
    print("Welcome to the assistant bot!")
    # Нескінченний цикл
    while True:
        user_input = input("Enter a command: ")  
        command, args = parse_input(user_input)
        
        # Закриття програми
        if command in ["close", "exit"]:
            print("Good bye!")
            break
        # Вітання
        elif command == "hello":
            print("How can I help you?")

        # Реалізація через словник функцій
        elif command in commands:
            print(commands[command](args, contacts))
        else:
            print('Invalid command')


if __name__ == "__main__":
    main()

