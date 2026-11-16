
def get_card_type(card):
    if card.startswith(("34", "37")) and len(card) == 15:
        return "American Express"
    elif card.startswith(("51", "52", "53", "54", "55")) and len(card) == 16:
        return "MasterCard"
    elif card.startswith("4") and len(card) in (13, 16):
        return "Visa"
    return None
def luhn_check(card):
    total = 0
    for i in range(len(card) - 1, -1, -1):
        digit = int(card[i])
        if (len(card) - 1 - i) % 2 == 1:
            digit *= 2
            if digit > 9:
                digit -= 9
        total += digit
    return total % 10 == 0
cards = [
    "4003600000000014",
    "5555555555554444",
    "5105105105105100",
    "4111111111111111",
    "4012888888881881",
    "378282246310005"
]
for card in cards:
    card_type = get_card_type(card)
    if card_type is None:
        print(card, "- Неизвестный тип карты")
    elif luhn_check(card):
        print(card, "-", card_type, "- Карта прошла проверку")
    else:
        print(card, "-", card_type, "- Ошибка контрольной суммы")