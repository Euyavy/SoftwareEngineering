
text = input("Введите текст: ")
words = text.split()
abbreviation = ""
for word in words:
    if len(word) >= 3:
        abbreviation += word[0].upper()
print("Аббревиатура:", abbreviation)
