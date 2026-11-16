
import random
import time
p = int(input("Введите количество примеров: "))
while p <= 0:
    print("Количество примеров должно быть больше 0!")
    p = int(input("Введите количество примеров: "))
correct = 0
total_time = 0
for i in range(p):
    a = random.randint(2, 9)
    b = random.randint(2, 9)
    result = a * b
    print(f"\nВопрос {i + 1}/{p}")
    start_time = time.time()
    while True:
        try:
            answer = int(input(f"{a} × {b} = "))
            break
        except ValueError:
            print("Введите целое число")
    time_spent = time.time() - start_time
    total_time += time_spent
    if answer == result:
        print(f"Верно (Время: {time_spent:.1f} сек)")
        correct += 1
    else:
        print(f"Неверно Правильно: {result} "
              f"(Время: {time_spent:.1f} сек)")
average_time = total_time / p
percentage = correct / p * 100
print("\n" + "=" * 50)
print("СТАТИСТИКА:")
print("=" * 50)
print(f"Общее время: {total_time:.1f} секунд")
print(f"Среднее время на вопрос: {average_time:.1f} сек")
print(f"Правильных ответов: {correct}/{p}")
print(f"Процент правильных ответов: {percentage:.1f}%")
