from datetime import date

name = input("Enter your name: ")
today = date.today()

while True:
    try:
        birth = date.fromisoformat(input("Enter your birth date (YYYY-MM-DD): "))
    except ValueError:
        print("Invalid date format. Please use YYYY-MM-DD.")
        continue
    if birth > today:
        print("Birth date cannot be in the future.")
        continue
    break

years = today.year - birth.year -((today.month, today.day) < (birth.month, birth.day))
months = (today.year - birth.year) * 12 + today.month - birth.month - (today.day < birth.day)

days = (today - birth).days

until_next_birthday = (date(today.year + 1, birth.month, birth.day) - today).days if (today.month, today.day) > (birth.month, birth.day) else (date(today.year, birth.month, birth.day) - today).days

print(f"Hello {name} you are {years} years, or {months} months, or {days} days old.")
print(f"Your next birthday is in {until_next_birthday} days.")
