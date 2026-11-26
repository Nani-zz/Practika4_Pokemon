# Практические задания №1–3 (лекция 4.1 «Шаблоны Django»)

## Практика №1 — PokéAPI (обычный Python)
Папка: `Практика_1_Pokemon_API`

```bash
cd Практика_1_Pokemon_API
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python main.py
```

Программа получает первые 20 покемонов, просит ввести имя и выводит имя, тип, вес, рост и способности.

## Практика №2 — Dog API (Django)
Папка: `Практика_2_Dog_API_Django`

```bash
cd Практика_2_Dog_API_Django
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

Открыть - `http://127.0.0.1:8000/`. Страница показывает список пород собак. Введите несколько пород через запятую и отправьте форму — появятся фотографии найденных пород.

## Практика №3 — Менеджер команды Pokémon (Django)
Папка: `Практика_3_Pokemon_Team_Django`

```bash
cd Практика_3_Pokemon_Team_Django
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

Открыть - `http://127.0.0.1:8000/`. Можно добавлять покемонов (без дубликатов), удалять их, просматривать характеристики, искать по имени и проводить тренировочный бой между двумя покемонами команды.
