text = input("Введите строку на русском языке: ")

vowels = 'аеёиоуыэюяАЕЁИОУЫЭЮЯ'
consonants = 'бвгджзйклмнпрстфхцчшщБВГДЖЗЙКЛМНПРСТФХЦЧШЩ'

vowel_count = sum(1 for char in text if char in vowels)
consonant_count = sum(1 for char in text if char in consonants)

print(f"Длина строки: {len(text)}")
print(f"Гласные: {vowel_count}")
print(f"Согласные: {consonant_count}")