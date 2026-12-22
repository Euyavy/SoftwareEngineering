
import xml.etree.ElementTree as ET
import matplotlib.pyplot as plt

def load_users_data():
    try:
        users_tree = ET.parse('users.xml')
        users = []

        for user_elem in users_tree.getroot().findall('user'):
            user = {
                'user_id': int(user_elem.find('user_id').text),
                'name': user_elem.find('name').text,
                'age': int(user_elem.find('age').text),
                'weight': int(user_elem.find('weight').text),
                'fitness_level': user_elem.find('fitness_level').text
            }

            users.append(user)

        return users

    except FileNotFoundError:
        print("Файл users.xml не найден")
        return []

def load_workouts_data():
    try:
        workouts_tree = ET.parse('workouts.xml')
        workouts = []

        for workout_elem in workouts_tree.getroot().findall('workout'):
            workout = {
                'workout_id': int(workout_elem.find('workout_id').text),
                'user_id': int(workout_elem.find('user_id').text),
                'date': workout_elem.find('date').text,
                'type': workout_elem.find('type').text,
                'duration': int(workout_elem.find('duration').text),
                'distance': float(workout_elem.find('distance').text),
                'calories': int(workout_elem.find('calories').text),
                'avg_heart_rate': int(workout_elem.find('avg_heart_rate').text),
                'intensity': workout_elem.find('intensity').text
            }

            workouts.append(workout)

        return workouts

    except FileNotFoundError:
        print("Файл workouts.xml не найден")
        return []

def get_stats(users, workouts):

    total_workouts = len(workouts)
    total_users = len(users)

    total_calories = sum(
        w['calories'] for w in workouts
    )

    total_duration = sum(
        w['duration'] for w in workouts
    )

    total_distance = sum(
        w['distance'] for w in workouts
    )

    print("\nОБЩАЯ СТАТИСТИКА")
    print("===========================")

    print(f"Всего тренировок: {total_workouts}")
    print(f"Всего пользователей: {total_users}")
    print(f"Сожжено калорий: {total_calories}")
    print(f"Общее время: {total_duration / 60:.1f} часов")
    print(f"Пройдено дистанции: {total_distance:.1f} км")

def analyze_user_activity(users):

    user_stats = []

    for user in users:

        workouts = user['workouts']

        total_workouts = len(workouts)

        total_calories = sum(
            w['calories'] for w in workouts
        )

        total_duration = sum(
            w['duration'] for w in workouts
        )

        user_stats.append({
            'name': user['name'],
            'fitness_level': user['fitness_level'],
            'workouts': total_workouts,
            'calories': total_calories,
            'duration': total_duration
        })

    user_stats.sort(
        key=lambda x: x['workouts'],
        reverse=True
    )

    print("\nТОП-3 АКТИВНЫХ ПОЛЬЗОВАТЕЛЕЙ:")

    for i, user in enumerate(user_stats[:3], 1):

        print(f"\n{i}. {user['name']} ({user['fitness_level']}):")
        print(f"Тренировок: {user['workouts']}")
        print(f"Калорий: {user['calories']}")
        print(f"Время: {user['duration'] / 60:.1f} часов")

    return user_stats

def analyze_workout_types(workouts):

    workout_types = {}

    for workout in workouts:

        workout_type = workout['type']

        if workout_type not in workout_types:
            workout_types[workout_type] = []

        workout_types[workout_type].append(workout)

    print("\nРАСПРЕДЕЛЕНИЕ ПО ТИПАМ ТРЕНИРОВОК:")

    total = len(workouts)

    if total == 0:
        print("Нет данных о тренировках")
        return workout_types

    for workout_type, items in workout_types.items():

        count = len(items)

        percentage = count / total * 100

        avg_duration = sum(
            w['duration'] for w in items
        ) / count

        avg_calories = sum(
            w['calories'] for w in items
        ) / count

        print(
            f"\n{workout_type}: {count} тренировок "
            f"({percentage:.1f}%)"
        )

        print(f"Средняя длительность: {avg_duration:.0f} мин")
        print(f"Средние калории: {avg_calories:.0f} ккал")

    return workout_types

def find_user_workouts(users, user_name):

    user = next(
        (u for u in users
         if u['name'].lower() == user_name.lower()),
        None
    )

    if user is None:
        print("Пользователь не найден")
        return []

    return user['workouts']

def analyze_user(user, workouts):

    if not workouts:
        print("У пользователя нет тренировок")
        return

    total_workouts = len(workouts)

    total_calories = sum(
        w['calories'] for w in workouts
    )

    total_duration = sum(
        w['duration'] for w in workouts
    )

    total_distance = sum(
        w['distance'] for w in workouts
    )

    avg_calories = total_calories / total_workouts

    workout_counts = {}

    for workout in workouts:

        workout_type = workout['type']

        if workout_type not in workout_counts:
            workout_counts[workout_type] = 0

        workout_counts[workout_type] += 1

    favorite_type = max(
        workout_counts,
        key=workout_counts.get
    )

    print(
        f"\nДЕТАЛЬНЫЙ АНАЛИЗ ДЛЯ ПОЛЬЗОВАТЕЛЯ: "
        f"{user['name']}"
    )

    print("===========================================")

    print(
        f"Возраст: {user['age']} лет, "
        f"Вес: {user['weight']} кг"
    )

    print(f"Уровень: {user['fitness_level']}")
    print(f"Тренировок: {total_workouts}")
    print(f"Сожжено калорий: {total_calories}")
    print(f"Общее время: {total_duration / 60:.1f} часов")
    print(f"Пройдено дистанции: {total_distance:.1f} км")
    print(f"Средние калории за тренировку: {avg_calories:.0f}")
    print(f"Любимый тип тренировки: {favorite_type}")

def plot_workout_types(workouts):

    workout_types = {}

    for workout in workouts:

        workout_type = workout['type']

        if workout_type not in workout_types:
            workout_types[workout_type] = 0

        workout_types[workout_type] += 1

    labels = list(workout_types.keys())
    values = list(workout_types.values())

    plt.figure(figsize=(8, 6))

    plt.pie(
        values,
        labels=labels,
        autopct='%1.1f%%',
        startangle=90
    )

    plt.title("Распределение типов тренировок")
    plt.show()

def plot_user_activity(users):

    names = []
    counts = []

    for user in users:

        names.append(user['name'])
        counts.append(len(user['workouts']))

    sorted_data = sorted(
        zip(names, counts),
        key=lambda x: x[1],
        reverse=True
    )

    names = [x[0] for x in sorted_data]
    counts = [x[1] for x in sorted_data]

    plt.figure(figsize=(10, 6))

    plt.bar(names, counts)

    plt.title("Активность пользователей")
    plt.xlabel("Пользователи")
    plt.ylabel("Количество тренировок")

    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()


def plot_workout_efficiency(workouts):

    workout_types = {}

    for workout in workouts:

        workout_type = workout['type']

        if workout_type not in workout_types:
            workout_types[workout_type] = {
                'calories': 0,
                'duration': 0
            }

        workout_types[workout_type]['calories'] += workout['calories']

        workout_types[workout_type]['duration'] += workout['duration']

    names = []
    efficiency = []

    for workout_type, data in workout_types.items():

        if data['duration'] > 0:

            result = (
                data['calories'] / data['duration']
            )

            names.append(workout_type)
            efficiency.append(result)

    plt.figure(figsize=(9, 6))

    plt.bar(names, efficiency)

    plt.title("Эффективность тренировок")
    plt.xlabel("Тип тренировки")
    plt.ylabel("Калории в минуту")

    plt.xticks(rotation=20)
    plt.tight_layout()
    plt.show()

def plot_user_comparison(users):

    names = []
    calories = []
    colors = []

    color_map = {
        'продвинутый': 'red',
        'средний': 'orange',
        'начальный': 'green'
    }

    for user in users:

        total_calories = sum(
            w['calories'] for w in user['workouts']
        )

        names.append(user['name'])
        calories.append(total_calories)

        colors.append(
            color_map.get(user['fitness_level'], 'gray')
        )

    sorted_data = sorted(
        zip(names, calories, colors),
        key=lambda x: x[1],
        reverse=True
    )

    names = [x[0] for x in sorted_data]
    calories = [x[1] for x in sorted_data]
    colors = [x[2] for x in sorted_data]

    plt.figure(figsize=(11, 6))

    plt.bar(names, calories, color=colors)

    plt.title("Сравнение пользователей по калориям")
    plt.xlabel("Пользователи")
    plt.ylabel("Общее количество калорий")

    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()


def main():

    users = load_users_data()
    workouts = load_workouts_data()

    if not users or not workouts:
        print("Не удалось загрузить данные")
        return

    for user in users:

        user['workouts'] = []

        for workout in workouts:

            if workout['user_id'] == user['user_id']:
                user['workouts'].append(workout)

    get_stats(users, workouts)

    analyze_user_activity(users)

    analyze_workout_types(workouts)

    user_name = input(
        "\nВведите имя пользователя для детального анализа: "
    )

    user = next(
        (u for u in users
         if u['name'].lower() == user_name.lower()),
        None
    )

    if user is not None:

        user_workouts = find_user_workouts(users, user_name)

        analyze_user(user, user_workouts)

    else:
        print("Пользователь не найден")

    plot_workout_types(workouts)

    plot_user_activity(users)

    plot_workout_efficiency(workouts)

    plot_user_comparison(users)

if __name__ == "__main__":
    main()
