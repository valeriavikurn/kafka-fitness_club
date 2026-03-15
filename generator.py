import json
import random
from datetime import datetime, timedelta

# Данные для генерации
clients = [
    "Иван Петров", "Елена Смирнова", "Алексей Иванов", "Ольга Козлова",
    "Дмитрий Сидоров", "Анна Морозова", "Сергей Волков", "Мария Лебедева",
    "Андрей Павлов", "Наталья Соколова", "Павел Новиков", "Татьяна Федорова",
    "Максим Морозов", "Юлия Васильева", "Артем Зайцев"
]

trainers = [
    "Александр Тренер", "Дмитрий Фитнесов", "Екатерина Йогова",
    "Михаил Силовой", "Анна Пилатес", "Сергей Кроссфитов"
]

workouts = [
    "Йога", "Пилатес", "Силовая тренировка", "CrossFit",
    "Zumba", "Стретчинг", "Бокс", "Функциональный тренинг"
]

membership_types = [
    "Разовый", "Дневной", "Безлимитный", "Абонемент на 8 занятий"
]


def generate_message():
    """Генерирует случайное событие посещения фитнес-клуба"""

    # Случайные данные
    client = random.choice(clients)
    trainer = random.choice(trainers)
    workout = random.choice(workouts)
    membership = random.choice(membership_types)

    # Генерация дат
    visit_date = datetime.now() - timedelta(days=random.randint(0, 30))
    visit_time = visit_date.strftime("%Y-%m-%d %H:%M:%S")

    # Продолжительность занятия (30-90 минут)
    duration = random.choice([30, 45, 60, 90])

    # Цена (от 300 до 3000 в зависимости от абонемента)
    if membership == "Разовый":
        price = random.randint(500, 800)
    elif membership == "Дневной":
        price = random.randint(1000, 1500)
    elif membership == "Безлимитный":
        price = random.randint(2500, 3500)
    else:  # Абонемент на 8 занятий
        price = random.randint(4000, 6000)

    # Рейтинг тренировки (1-5)
    rating = round(random.uniform(3.0, 5.0), 1)

    data = {
        "event_type": "gym_visit",
        "client": client,
        "trainer": trainer,
        "workout": workout,
        "membership_type": membership,
        "visit_datetime": visit_time,
        "duration_minutes": duration,
        "price": price,
        "client_rating": rating,
        "timestamp": datetime.utcnow().isoformat()
    }

    return json.dumps(data, ensure_ascii=False)