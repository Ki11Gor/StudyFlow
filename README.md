
# 📚 StudyFlow 2.1

![Python](https://img.shields.io/badge/Python-3.13%20%7C%203.14-blue?logo=python)
![Flask](https://img.shields.io/badge/Flask-3.1-black?logo=flask)
![SQLite](https://img.shields.io/badge/SQLite-Database-blue?logo=sqlite)
![HTML5](https://img.shields.io/badge/HTML5-Frontend-orange?logo=html5)
![CSS3](https://img.shields.io/badge/CSS3-Styles-blue?logo=css3)
![JavaScript](https://img.shields.io/badge/JavaScript-Frontend-yellow?logo=javascript)
![Tests](https://img.shields.io/badge/Tests-12%20passed-brightgreen)
![Coverage](https://img.shields.io/badge/Coverage-84%25-brightgreen)
![Version](https://img.shields.io/badge/Version-2.1.0-blueviolet)
![Docker](https://img.shields.io/badge/Docker-Enabled-blue?logo=docker)
![Render](https://img.shields.io/badge/Render-Deployed-black?logo=render)

Вебзастосунок для **планування навчання та керування навчальними завданнями**.

---

## 📖 Опис проєкту

**StudyFlow** — вебзастосунок для студентів та учнів, який допомагає організовувати навчальний процес, контролювати дедлайни та відстежувати виконання завдань.

Перша версія проєкту була створена в межах навчальної практики зі створення програмних продуктів.

Під час другої частини практики було проведено доопрацювання MVP, розширено функціональність, покращено безпеку, інтерфейс та якість програмного коду.

---

## 🚀 Що нового у StudyFlow 2.1

- 🔍 Пошук завдань за назвою та описом.
- 📚 Фільтрація за навчальним предметом.
- 🎯 Фільтрація за пріоритетом.
- 🔄 Одночасне використання декількох фільтрів.
- 🔢 Лічильник знайдених завдань.
- 🎨 Кольорові індикатори статусів.
- 📱 Покращений адаптивний інтерфейс.
- 🔐 Зберігання секретного ключа у змінних середовища.
- 🐛 Виправлення трьох відомих функціональних помилок.
- 🧹 Рефакторинг серверної частини.
- 🧪 Розширення автоматизованих тестів до 12.
- 📈 Збільшення покриття серверного коду до 84%.
- 🐳 Контейнеризація за допомогою Docker.
- ⚙️ Запуск серверної частини через Gunicorn.
- 💾 Постійне локальне сховище Docker Volume.
- ☁️ Автоматичне розгортання на Render.
- 🛡️ Покращення безпеки застосунку.
- 🔐 Дев'ять захисних HTTP-заголовків.
- 🎨 Оновлений графічний інтерфейс.
- 📱 Покращена мобільна адаптивність.
- 🧭 Іконки навігаційного меню.

---

## 🌐 Публічна версія

[Відкрити StudyFlow](https://studyflow-hs74.onrender.com)

Автоматичне розгортання виконується на Render
після інтеграції змін у гілку main.

---

## 🐳 Запуск через Docker

Перед запуском необхідно встановити Docker Desktop
та створити файл `.env` із власним SECRET_KEY.

```powershell
docker compose up --build -d
```

Перевірка стану контейнера:

```powershell
docker compose ps
```

Локальна адреса: http://127.0.0.1:8080

Зупинка застосунку:

```powershell
docker compose down
```

Для запуску використовується Python 3.14 та Gunicorn.
Дані SQLite зберігаються у Docker Volume.

---

## 🛡️ Результати аудиту безпеки

| Інструмент | Результат |
|---|---|
| pip-audit | 0 відомих вразливостей |
| Bandit | 0 зауважень |
| Docker Scout | 60 → 32 вразливості |
| OWASP ZAP | 0 High, 0 Medium, 0 Low |
| HTTP Security Headers | 9 заголовків |
| Pylint | 9,83/10 |
| Pytest | 12/12 |
| Покриття серверних модулів | 83,97% |

Результати OWASP ZAP отримано під час пасивного
сканування без авторизації.

Залишкові вразливості Docker-образу потребують
подальшого моніторингу.

---

## 📖 Документація

- [Інструкція користувача](docs/USER_GUIDE.md)
- [Інструкція з розгортання](docs/DEPLOYMENT.md)
- [Історія змін](CHANGELOG.md)

---

## ⚠️ Відомі обмеження

- На безкоштовному тарифі Render дані SQLite
  можуть втрачатися після повторного розгортання.
- Після періоду неактивності перший запуск
  публічної версії може займати більше часу.
- Необхідне подальше тестування безпеки.
- Залишкові вразливості Docker-образу
  потребують подальшого моніторингу.


---

## ✨ Основні можливості

### 👤 Користувачі

- Реєстрація облікового запису.
- Авторизація користувача.
- Завершення користувацької сесії.
- Обмеження доступу до персональних даних.
- Хешування паролів.

### 📚 Навчальні предмети

- Створення предметів.
- Перегляд списку предметів.
- Редагування предметів.
- Видалення предметів.

### ✅ Навчальні завдання

- Створення та редагування завдань.
- Додавання опису.
- Прив'язка до навчального предмета.
- Встановлення дедлайну.
- Вибір пріоритету.
- Зміна статусу виконання.
- Видалення завдань.

### 🔎 Пошук та фільтрація

- Пошук за назвою або описом.
- Фільтрація за статусом.
- Фільтрація за предметом.
- Фільтрація за пріоритетом.
- Комбінована фільтрація.
- Скидання параметрів пошуку.

### 🎨 Статуси завдань

| Статус | Призначення |
|---|---|
| 🔵 Заплановано | Завдання очікує виконання |
| 🟡 В процесі | Робота над завданням триває |
| 🟢 Виконано | Завдання завершено |

### 📊 Статистика

- Загальна кількість завдань.
- Кількість запланованих завдань.
- Кількість завдань у процесі.
- Кількість виконаних завдань.
- Відсоток виконання.
- Перелік найближчих невиконаних завдань.

---

## 🛠 Технологічний стек

| Компонент | Технології |
|---|---|
| Back-end | Python, Flask |
| Front-end | HTML5, CSS3, JavaScript |
| API | REST API, JSON, Fetch API |
| Database | SQLite |
| ORM | Flask-SQLAlchemy |
| Security | Werkzeug, Flask Session, python-dotenv |
| Testing | pytest, pytest-cov, coverage |
| Version Control | Git, GitHub |
| Containerization | Docker, Docker Compose |
| Web Server | Gunicorn |
| Hosting | Render |

---

## 🏗 Архітектура

StudyFlow використовує клієнт-серверну архітектуру.

```mermaid
flowchart TD
    A[Користувач] --> B[HTML / CSS / JavaScript]
    B <-->|HTTP / JSON| C[Flask REST API]
    C --> D[Auth / Subjects / Tasks]
    D --> E[Flask-SQLAlchemy]
    E <--> F[(SQLite)]
```

Клієнтська частина забезпечує взаємодію користувача із застосунком.

Серверна частина обробляє HTTP-запити, виконує перевірку даних, керує користувацькими сесіями та працює з базою даних.

---

## 📂 Структура проєкту

```text
StudyFlow/
│
├── app.py
├── models.py
├── requirements.txt
├── README.md
├── CHANGELOG.md
├── Dockerfile
├── docker-compose.yml
├── .dockerignore
├── docs/
│   ├── USER_GUIDE.md
│   └── DEPLOYMENT.md
├── .gitignore
├── .env.example
│
├── routes/
│   ├── __init__.py
│   ├── auth.py
│   ├── subjects.py
│   ├── tasks.py
│   └── helpers.py
│
├── templates/
│   ├── index.html
│   ├── login.html
│   ├── register.html
│   ├── subjects.html
│   ├── tasks.html
│   ├── add_task.html
│   ├── edit_task.html
│   └── statistics.html
│
├── static/
│   ├── css/
│   │   └── style.css
│   └── js/
│       └── script.js
│
└── tests/
    └── test_app.py
```

---

## 🔌 REST API

### Авторизація

| Метод | Endpoint | Призначення |
|---|---|---|
| POST | `/api/register` | Реєстрація |
| POST | `/api/login` | Авторизація |
| POST | `/api/logout` | Завершення сесії |

### Навчальні предмети

| Метод | Endpoint | Призначення |
|---|---|---|
| GET | `/api/subjects` | Отримання предметів |
| POST | `/api/subjects` | Створення предмета |
| PUT | `/api/subjects/<id>` | Редагування предмета |
| DELETE | `/api/subjects/<id>` | Видалення предмета |

### Навчальні завдання

| Метод | Endpoint | Призначення |
|---|---|---|
| GET | `/api/tasks` | Отримання завдань |
| GET | `/api/tasks/<id>` | Отримання завдання |
| POST | `/api/tasks` | Створення завдання |
| PUT | `/api/tasks/<id>` | Редагування завдання |
| DELETE | `/api/tasks/<id>` | Видалення завдання |
| GET | `/api/tasks/upcoming` | Найближчі завдання |
| GET | `/api/statistics` | Статистика виконання |

Пошук та додаткова фільтрація виконуються на клієнтській стороні за допомогою JavaScript.

---

## 🚀 Встановлення та запуск

### 1. Клонування репозиторію

```powershell
git clone https://github.com/Ki11Gor/StudyFlow.git
cd StudyFlow
```

### 2. Створення віртуального середовища

```powershell
py -m venv .venv
```

### 3. Активація середовища

```powershell
.\.venv\Scripts\Activate.ps1
```

Якщо PowerShell блокує активацію, можна використовувати Python безпосередньо з `.venv\Scripts\python.exe`.

### 4. Встановлення залежностей

```powershell
python -m pip install -r requirements.txt
```

### 5. Налаштування змінних середовища

Створіть файл `.env` у кореневій папці проєкту:

```powershell
python -c "from pathlib import Path; import secrets; Path('.env').open('x', encoding='utf-8').write('SECRET_KEY=' + secrets.token_hex(32) + '\nFLASK_DEBUG=0\n')"
```

Приклад структури файла:

```dotenv
SECRET_KEY=<your-secret-key>
FLASK_DEBUG=0
```

Файл `.env` є приватним та не завантажується до GitHub.

### 6. Запуск застосунку

```powershell
python app.py
```

Відкрийте у браузері:

http://127.0.0.1:5000

База даних SQLite створюється автоматично під час першого запуску.

Сервер Flask використовується для локальної розробки та тестування.

---

## 🔐 Покращення безпеки

У другій версії StudyFlow реалізовано:

- винесення секретного ключа зі вихідного коду;
- використання змінних середовища;
- захист файла `.env` через `.gitignore`;
- вимкнення Debug Mode за замовчуванням;
- завершення користувацької сесії через API;
- перевірку належності навчальних даних поточному користувачу.

---

## 🧪 Автоматизоване тестування

Для перевірки серверної частини використовується pytest.

```powershell
python -m pytest -v
```

Перевірка покриття:

```powershell
python -m pytest --cov=routes --cov-report=term-missing -v
```

Створення HTML-звіту:

```powershell
python -m pytest --cov=routes --cov-report=html --cov-fail-under=70
```

Відкриття звіту:

```powershell
start htmlcov/index.html
```

### Результати тестування

| Модуль | Покриття |
|---|---:|
| auth.py | 86% |
| helpers.py | 100% |
| subjects.py | 83% |
| tasks.py | 83% |
| **Загальне покриття** | **84%** |

**Результат: 12 успішних тестів без попереджень.**

---

## 📈 Результати доопрацювання

| Показник | Початкова версія | StudyFlow 2.0 |
|---|---:|---:|
| Автоматизовані тести | 5 | 12 |
| Покриття серверного коду | 51% | 84% |
| Відомі функціональні баги | 3 | 0 |
| Пошук завдань | Ні | Так |
| Фільтрація за предметом | Ні | Так |
| Фільтрація за пріоритетом | Ні | Так |
| Індикатори статусів | Ні | Так |
| Змінні середовища | Ні | Так |

Усі чотири заплановані KPI проєкту доопрацювання досягнуто за результатами виконаних перевірок.

---

## 🌐 Кросбраузерне тестування

Застосунок перевірено у:

- Google Chrome;
- Microsoft Edge;
- мобільному режимі Chrome DevTools.

Інтерфейс адаптується до різних розмірів екрана.

---

## 🔮 Подальший розвиток

- 📅 Календар навчальних завдань.
- 🔔 Система нагадувань.
- 🌙 Темна тема.
- 📊 Розширена статистика.
- 👥 Навчальні групи.
- 🗄 Перехід на PostgreSQL.
- 📱 Мобільний застосунок.

---

## 📌 Статус проєкту

StudyFlow 2.1 — вдосконалена версія навчального MVP,
що включає оновлений інтерфейс, контейнеризацію,
покращення безпеки та публічне розгортання на Render.

---

## 👨‍💻 Автор

**Сидоренко Григорій**

Спеціальність: 122 Комп'ютерні науки

GitHub: [Ki11Gor](https://github.com/Ki11Gor)

---

## 📚 Використані джерела

- [Python Documentation](https://docs.python.org/3/)
- [Flask Documentation](https://flask.palletsprojects.com/)
- [Flask-SQLAlchemy Documentation](https://flask-sqlalchemy.palletsprojects.com/)
- [MDN Web Docs](https://developer.mozilla.org/)
- [pytest Documentation](https://docs.pytest.org/)
- [Coverage.py Documentation](https://coverage.readthedocs.io/)
- [GitHub Documentation](https://docs.github.com/)

---

