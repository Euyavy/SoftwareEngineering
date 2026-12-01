def remove_brackets(text):
    while '(' in text and ')' in text:
        left = text.rfind('(')
        right = text.find(')', left)

        if right == -1:
            break

        text = text[:left] + text[right + 1:]

    return ' '.join(text.split())
text = input("Введите исходный текст: ")
result = remove_brackets(text)
print("Укороченный текст:", result)