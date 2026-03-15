# Fitness Club Kafka Streaming

Лабораторная работа №1
Потоковая обработка данных с использованием Apache Kafka.

## Тема
Спортивный клуб (фитнес-центр)

Моделируются события посещения фитнес-клуба клиентами.

## Формат данных

```json
{
  "event_type": "gym_visit",
  "client": "Иван Петров",
  "trainer": "Александр Тренер",
  "workout": "Йога",
  "membership_type": "Безлимитный",
  "visit_datetime": "2025-03-01 15:30:00",
  "duration_minutes": 60,
  "price": 3000,
  "client_rating": 4.5,
  "timestamp": "2025-03-01T12:30:00.123Z"
}
```

Файлы проекта
producer.py — отправляет сообщения в Kafka

consumer.py — получает и проверяет сообщения

generator.py — генерирует случайные данные о посещениях

validator.py — проверяет корректность данных

requirements.txt — список зависимостей

Установка
bash
# Создать виртуальное окружение
```bash
python -m venv .venv
```

# Активировать (Windows)
.venv\Scripts\activate

# Установить зависимости
pip install -r requirements.txt
Запуск Kafka
bash
# Терминал 1 - ZooKeeper
cd C:\kafka
.\bin\windows\zookeeper-server-start.bat .\config\zookeeper.properties

# Терминал 2 - Kafka
cd C:\kafka
.\bin\windows\kafka-server-start.bat .\config\server.properties
Запуск приложения
bash
# Терминал 3 - Consumer
python consumer.py

# Терминал 4 - Producer
python producer.py
Валидация
Consumer проверяет:

наличие всех полей

корректный тип события (gym_visit)

положительную цену

допустимую продолжительность (30, 45, 60, 90 минут)

рейтинг в диапазоне 1.0-5.0

непустые имена клиента и тренера

Зависимости
text
kafka-python
text