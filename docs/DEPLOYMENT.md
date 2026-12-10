
# Інструкція з розгортання StudyFlow 2.1

## 1. Системні вимоги

- Git.
- Python 3.13 або 3.14.
- Docker Desktop.
- Docker Compose.
- Сучасний веббраузер.

## 2. Отримання вихідного коду

```powershell
git clone https://github.com/Ki11Gor/StudyFlow.git
cd StudyFlow
```

## 3. Налаштування середовища

Створіть файл .env у кореневій папці проєкту.

```powershell
python -c "from pathlib import Path; import secrets; Path('.env').open('x', encoding='utf-8').write('SECRET_KEY=' + secrets.token_hex(32) + '\nFLASK_DEBUG=0\n')"
```

Якщо файл .env уже існує, повторно створювати
його не потрібно.

SECRET_KEY є конфіденційним значенням
і не повинен завантажуватися до GitHub.

## 4. Запуск через Docker

Запустіть Docker Desktop.

```powershell
docker compose up --build -d
```

Перевірте стан контейнера:

```powershell
docker compose ps
```

Адреса застосунку:

http://127.0.0.1:8080

## 5. Перегляд журналів

```powershell
docker compose logs -f
```

## 6. Зупинка застосунку

```powershell
docker compose down
```

Дані SQLite зберігаються у Docker Volume.

Не використовуйте параметр -v під час зупинки,
якщо потрібно зберегти дані.

## 7. Локальний запуск без Docker

Створіть віртуальне середовище:

```powershell
python -m venv .venv
```

Активуйте його:

```powershell
.\.venv\Scripts\Activate.ps1
```

Встановіть залежності:

```powershell
python -m pip install -r requirements.txt
```

Запустіть застосунок:

```powershell
python app.py
```

Адреса:

http://127.0.0.1:5000

## 8. Автоматизоване тестування

```powershell
python -m pytest --cov=routes --cov-report=term-missing --cov-fail-under=70 -v
```

## 9. Розгортання на Render

1. Створіть Web Service.
2. Підключіть GitHub-репозиторій StudyFlow.
3. Оберіть середовище Docker.
4. Вкажіть гілку main.
5. Додайте змінну середовища SECRET_KEY.
6. Встановіть FLASK_DEBUG зі значенням 0.
7. Увімкніть автоматичне розгортання.
8. Запустіть Deploy.

Для запуску серверної частини використовується
Gunicorn із конфігурацією, визначеною в Dockerfile.

Публічна адреса:

https://studyflow-hs74.onrender.com

## 10. Перевірка розгортання

Переконайтеся, що сервіс має статус
Deploy succeeded / Live.

Перевірте доступність застосунку:

```powershell
curl.exe -s -D - -o NUL https://studyflow-hs74.onrender.com/login
```

Очікуваний результат — HTTP 200 OK.

## 11. Збереження даних

Локально база SQLite зберігається у Docker Volume.

На безкоштовному тарифі Render постійне
дискове сховище відсутнє.

Для подальшого розвитку рекомендовано
використовувати PostgreSQL.

## 12. Оновлення локальної версії

```powershell
git switch main
git pull origin main
docker compose up --build -d
```
