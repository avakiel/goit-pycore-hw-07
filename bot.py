from classes import AddressBook, Record


def input_error(func):
    def inner(*args, **kwargs):
        try:
            return func(*args, **kwargs)
        except ValueError as e:
            return f"Error: {str(e)}"
        except KeyError as e:
            return f"Error: {str(e)}"
        except IndexError:
            return "Error: Not enough arguments provided."
        except Exception as e:
            return f"Error: {str(e)}"
    return inner


def parse_input(user_input):
    parts = user_input.strip().split()
    if not parts:
        return "", []
    cmd = parts[0].lower()
    args = parts[1:] if len(parts) > 1 else []
    return cmd, *args


@input_error
def add_contact(args, book: AddressBook):
    if len(args) < 2:
        return "Error: Please provide name and phone number. Usage: add [name] [phone]"
    
    name, phone, *_ = args
    
    if phone:
        from classes import Phone
        Phone(phone)
    
    record = book.find(name)
    message = "Contact updated."
    
    if record is None:
        record = Record(name)
        book.add_record(record)
        message = "Contact added."
    
    if phone:
        record.add_phone(phone)
    
    return message


@input_error
def change_phone(args, book: AddressBook):
    if len(args) < 3:
        return "Error: Please provide name, old phone and new phone. Usage: change [name] [old_phone] [new_phone]"
    
    name, old_phone, new_phone, *_ = args
    record = book.find(name)
    
    if record is None:
        return f"Error: Contact '{name}' not found."
    
    record.edit_phone(old_phone, new_phone)
    return "Phone number updated."


@input_error
def show_phone(args, book: AddressBook):
    if len(args) < 1:
        return "Error: Please provide a name. Usage: phone [name]"
    
    name, *_ = args
    record = book.find(name)
    
    if record is None:
        return f"Error: Contact '{name}' not found."
    
    if not record.phones:
        return f"Contact '{name}' has no phone numbers."
    
    phones_str = '; '.join(p.value for p in record.phones)
    return f"{name}: {phones_str}"


@input_error
def show_all(args, book: AddressBook):
    if not book.data:
        return "Address book is empty."
    
    result = []
    for name, record in book.data.items():
        result.append(str(record))
    
    return "\n".join(result)


@input_error
def add_birthday(args, book: AddressBook):
    if len(args) < 2:
        return "Error: Please provide name and birthday. Usage: add-birthday [name] [DD.MM.YYYY]"
    
    name, birthday_str, *_ = args
    record = book.find(name)
    
    if record is None:
        return f"Error: Contact '{name}' not found."
    
    record.add_birthday(birthday_str)
    return f"Birthday added for {name}."


@input_error
def show_birthday(args, book: AddressBook):
    if len(args) < 1:
        return "Error: Please provide a name. Usage: show-birthday [name]"
    
    name, *_ = args
    record = book.find(name)
    
    if record is None:
        return f"Error: Contact '{name}' not found."
    
    if record.birthday is None:
        return f"Contact '{name}' has no birthday set."
    
    return f"{name}'s birthday: {record.birthday}"


@input_error
def birthdays(args, book: AddressBook):
    upcoming = book.get_upcoming_birthdays()
    
    if not upcoming:
        return "No birthdays in the next week."
    
    result = []
    for item in upcoming:
        result.append(f"{item['name']}: {item['congratulation_date']}")
    
    return "\n".join(result)


def main():
    book = AddressBook()
    print("Welcome to the assistant bot!")
    
    while True:
        user_input = input("Enter a command: ")
        command, *args = parse_input(user_input)
        
        if command in ["close", "exit"]:
            print("Good bye!")
            break
        
        elif command == "hello":
            print("How can I help you?")
        
        elif command == "add":
            print(add_contact(args, book))
        
        elif command == "change":
            print(change_phone(args, book))
        
        elif command == "phone":
            print(show_phone(args, book))
        
        elif command == "all":
            print(show_all(args, book))
        
        elif command == "add-birthday":
            print(add_birthday(args, book))
        
        elif command == "show-birthday":
            print(show_birthday(args, book))
        
        elif command == "birthdays":
            print(birthdays(args, book))
        
        else:
            print("Invalid command.")


if __name__ == "__main__":
    main()

