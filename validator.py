import json


def validate(message):
    """Проверяет корректность сообщения о посещении фитнес-клуба"""

    try:
        data = json.loads(message)

        # Обязательные поля
        required_fields = [
            "event_type",
            "client",
            "trainer",
            "workout",
            "membership_type",
            "visit_datetime",
            "duration_minutes",
            "price",
            "client_rating"
        ]

        # Проверка наличия всех полей
        for field in required_fields:
            if field not in data:
                print(f"Missing field: {field}")
                return False

        # Проверка типа события
        if data["event_type"] != "gym_visit":
            return False

        # Проверка цены
        if data["price"] <= 0:
            return False

        # Проверка продолжительности
        if data["duration_minutes"] not in [30, 45, 60, 90]:
            return False

        # Проверка рейтинга
        if data["client_rating"] < 1.0 or data["client_rating"] > 5.0:
            return False

        # Проверка, что имена не пустые
        if not data["client"] or not data["trainer"]:
            return False

        return True

    except json.JSONDecodeError:
        print("Invalid JSON")
        return False
    except Exception as e:
        print(f"Validation error: {e}")
        return False