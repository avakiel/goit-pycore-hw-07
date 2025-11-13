from collections import UserDict
from datetime import datetime, timedelta, date


class Field:
    def __init__(self, value):
        self.value = value

    def __str__(self):
        return str(self.value)


class Name(Field):
    def __init__(self, value):
        if value is None or str(value).strip() == "":
            raise ValueError("Name cannot be empty")
        super().__init__(str(value).strip())


class Phone(Field):
    def __init__(self, value):
        self._validate(value)
        super().__init__(value)

    @staticmethod
    def _validate(value):
        if not isinstance(value, str):
            raise ValueError("Phone number must be a string")
        if not value.isdigit() or len(value) != 10:
            raise ValueError("Phone number must consist of exactly 10 digits")

    @property
    def value(self):
        return self._value

    @value.setter
    def value(self, new_value):
        self._validate(new_value)
        self._value = new_value


class Birthday(Field):
    def __init__(self, value):
        self._validate(value)
        super().__init__(value)

    @staticmethod
    def _validate(value):
        if not isinstance(value, str):
            raise ValueError("Birthday must be a string")
        try:
            datetime.strptime(value, "%d.%m.%Y")
        except ValueError:
            raise ValueError("Invalid date format. Use DD.MM.YYYY")

    @property
    def value(self):
        return self._value

    @value.setter
    def value(self, new_value):
        if isinstance(new_value, str):
            self._validate(new_value)
            self._value = datetime.strptime(new_value, "%d.%m.%Y").date()
        elif isinstance(new_value, datetime):
            self._value = new_value.date()
        elif isinstance(new_value, date):
            self._value = new_value
        else:
            self._value = new_value

    def __str__(self):
        return self._value.strftime("%d.%m.%Y")


class Record:
    def __init__(self, name):
        self.name = Name(name)
        self.phones = []
        self.birthday = None

    def add_phone(self, phone):
        phone_obj = phone if isinstance(phone, Phone) else Phone(phone)
        self.phones.append(phone_obj)
        return phone_obj

    def remove_phone(self, phone):
        phone_obj = self.find_phone(phone)
        if phone_obj is None:
            raise ValueError("Phone number not found")
        self.phones.remove(phone_obj)
        return phone_obj

    def edit_phone(self, old_phone, new_phone):
        phone_obj = self.find_phone(old_phone)
        if phone_obj is None:
            raise ValueError("Phone number not found")
        phone_obj.value = new_phone
        return phone_obj

    def find_phone(self, phone):
        search_value = phone.value if isinstance(phone, Phone) else phone
        for phone_obj in self.phones:
            if phone_obj.value == search_value:
                return phone_obj
        return None

    def add_birthday(self, birthday):
        self.birthday = Birthday(birthday)
        return self.birthday

    def __str__(self):
        phones_str = '; '.join(p.value for p in self.phones)
        birthday_str = f", birthday: {self.birthday}" if self.birthday else ""
        return f"Contact name: {self.name.value}, phones: {phones_str}{birthday_str}"


class AddressBook(UserDict):
    def add_record(self, record: Record):
        self.data[record.name.value] = record

    def find(self, name: str):
        return self.data.get(name)

    def delete(self, name: str):
        if name in self.data:
            del self.data[name]
        else:
            raise KeyError(f"Record with name '{name}' does not exist")

    def get_upcoming_birthdays(self):
        today = datetime.today().date()
        next_week = today + timedelta(days=7)
        upcoming_birthdays = []

        for name, record in self.data.items():
            if record.birthday is None:
                continue

            birthday_date = record.birthday.value
            
            birthday_this_year = birthday_date.replace(year=today.year)
            
            if birthday_this_year < today:
                birthday_this_year = birthday_date.replace(year=today.year + 1)
            
            if today <= birthday_this_year <= next_week:
                congratulation_date = birthday_this_year
                
                if birthday_this_year.weekday() >= 5:
                    days_to_monday = 7 - birthday_this_year.weekday()
                    congratulation_date = birthday_this_year + timedelta(days=days_to_monday)
                
                upcoming_birthdays.append({
                    "name": name,
                    "congratulation_date": congratulation_date.strftime("%d.%m.%Y")
                })

        upcoming_birthdays.sort(key=lambda x: datetime.strptime(x["congratulation_date"], "%d.%m.%Y").date())
        
        return upcoming_birthdays

