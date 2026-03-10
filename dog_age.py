try:
    human_age = int(input("Введіть ваш вік: "))
    dog_age = human_age * 7

    print(f"Ваш вік у собачих роках: {dog_age}")
except ValueError:
    print("Будь ласка, введіть числове значення для віку.")