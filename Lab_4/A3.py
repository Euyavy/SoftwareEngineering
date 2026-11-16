
packets = input("Введите последовательность из 0 и 1: ")
while len(packets) < 5 or not all(char in "01" for char in packets):
    print("Ошибка! Строка должна содержать минимум 5 символов")
    print("Используйте только 0 и 1.")
    packets = input("Введите последовательность заново: ")
total_packets = len(packets)
lost_packets = packets.count("0")
current_streak = 0
max_streak = 0
for packet in packets:
    if packet == "0":
        current_streak += 1
        if current_streak > max_streak:
            max_streak = current_streak
    else:
        current_streak = 0
loss_percent = lost_packets / total_packets * 100
if loss_percent <= 1:
    quality = "Отличное качество"
elif loss_percent <= 5:
    quality = "Хорошее качество"
elif loss_percent <= 10:
    quality = "Удовлетворительное качество"
elif loss_percent <= 20:
    quality = "Плохое качество"
else:
    quality = "Критическое состояние сети"
print("\nРЕЗУЛЬТАТЫ:")
print("Общее количество пакетов:", total_packets)
print("Количество потерянных пакетов:", lost_packets)
print("Длина самой длинной последовательности потерь:",
      max_streak)
print(f"Процент потерь: {loss_percent:.1f}%")
print("Качество связи:", quality)
