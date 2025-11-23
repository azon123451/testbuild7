# 🚀 Деплой Vape Shop Bot

## Варианты хостинга

### ⭐ Рекомендуемые бесплатные платформы:
1. **Render** (Лучший вариант) - Бесплатно, без ограничений
2. **Railway** - Бесплатно, но с лимитом часов
3. **PythonAnywhere** - Бесплатно, для Python приложений
4. **Heroku** - Платно (с 2022 года)

---

## 1️⃣ Деплой на Render (РЕКОМЕНДУЕТСЯ)

### Шаг 1: Подготовка файлов

Создайте файл `render.yaml`:

```yaml
services:
  - type: web
    name: vape-shop-web
    env: python
    buildCommand: pip install -r requirements.txt
    startCommand: gunicorn -w 4 -b 0.0.0.0:$PORT app:app
    envVars:
      - key: PYTHON_VERSION
        value: 3.11.0
```

Создайте `Procfile`:
```
web: gunicorn app:app
worker: python bot.py
```

### Шаг 2: Обновите requirements.txt
Добавьте gunicorn:
```txt
python-telegram-bot==20.7
flask==3.0.0
flask-cors==4.0.0
gunicorn==21.2.0
```

### Шаг 3: Загрузите на GitHub

```bash
git init
git add .
git commit -m "Initial commit"
git branch -M main
git remote add origin https://github.com/ваш_username/ваш_репозиторий.git
git push -u origin main
```

### Шаг 4: Деплой на Render

1. Зайдите на [render.com](https://render.com)
2. Зарегистрируйтесь через GitHub
3. Нажмите **"New +"** → **"Web Service"**
4. Подключите ваш GitHub репозиторий
5. Настройки:
   - **Name**: vape-shop-web
   - **Environment**: Python 3
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `gunicorn -w 4 -b 0.0.0.0:$PORT app:app`
6. Нажмите **"Create Web Service"**

### Шаг 5: Деплой бота

1. Нажмите **"New +"** → **"Background Worker"**
2. Выберите тот же репозиторий
3. Настройки:
   - **Name**: vape-shop-bot
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `python bot.py`
4. Нажмите **"Create Background Worker"**

### Шаг 6: Обновите URL в bot.py

Render даст вам URL типа: `https://vape-shop-web.onrender.com`

Обновите в `bot.py`:
```python
WEB_APP_URL = 'https://vape-shop-web.onrender.com'
```

Закоммитьте и запушьте:
```bash
git add bot.py
git commit -m "Update WEB_APP_URL"
git push
```

Render автоматически передеплоит приложение.

---

## 2️⃣ Деплой на Railway

### Шаг 1: Подготовка

Создайте `Procfile`:
```
web: gunicorn -w 4 -b 0.0.0.0:$PORT app:app
worker: python bot.py
```

Создайте `railway.json`:
```json
{
  "version": 2,
  "builds": [
    {
      "src": "app.py",
      "use": "@railway/python"
    }
  ]
}
```

### Шаг 2: Загрузите на GitHub

```bash
git init
git add .
git commit -m "Initial commit"
git push -u origin main
```

### Шаг 3: Деплой

1. Зайдите на [railway.app](https://railway.app)
2. Войдите через GitHub
3. Нажмите **"New Project"** → **"Deploy from GitHub repo"**
4. Выберите ваш репозиторий
5. Railway автоматически определит Python и задеплоит

### Шаг 4: Добавьте сервис для бота

1. В проекте нажмите **"+ New"** → **"GitHub Repo"**
2. Выберите тот же репозиторий
3. В настройках измените Start Command на: `python bot.py`

### Шаг 5: Получите URL

Railway даст вам домен. Обновите `WEB_APP_URL` в `bot.py` и запушьте изменения.

---

## 3️⃣ Деплой на PythonAnywhere

### Шаг 1: Регистрация

1. Зайдите на [pythonanywhere.com](https://www.pythonanywhere.com)
2. Зарегистрируйтесь (бесплатный аккаунт)

### Шаг 2: Загрузите код

В консоли PythonAnywhere:

```bash
cd ~
git clone https://github.com/ваш_username/ваш_репозиторий.git
cd ваш_репозиторий
pip3 install --user -r requirements.txt
python3 database.py  # Инициализация БД
```

### Шаг 3: Настройте Web App

1. Перейдите в **"Web"** → **"Add a new web app"**
2. Выберите **Manual configuration** → **Python 3.10**
3. В разделе **Code**:
   - **Source code**: `/home/ваш_username/ваш_репозиторий`
   - **Working directory**: `/home/ваш_username/ваш_репозиторий`
4. В **WSGI configuration file** замените содержимое на:

```python
import sys
path = '/home/ваш_username/ваш_репозиторий'
if path not in sys.path:
    sys.path.append(path)

from app import app as application
```

5. Нажмите **Reload** вверху страницы

### Шаг 4: Запустите бота

В консоли:
```bash
cd ~/ваш_репозиторий
python3 bot.py
```

Чтобы бот работал постоянно, используйте **Always-on task** (платная опция) или сторонний сервис для бота.

### Шаг 5: Обновите URL

Ваш URL будет: `https://ваш_username.pythonanywhere.com`

Обновите `WEB_APP_URL` в `bot.py`.

---

## 4️⃣ Деплой на Vercel (только для Web App)

⚠️ **Важно**: Vercel хорошо работает с Flask, но для Telegram бота нужен отдельный хостинг.

### Шаг 1: Создайте vercel.json

```json
{
  "version": 2,
  "builds": [
    {
      "src": "app.py",
      "use": "@vercel/python"
    }
  ],
  "routes": [
    {
      "src": "/(.*)",
      "dest": "app.py"
    }
  ]
}
```

### Шаг 2: Обновите app.py

Добавьте в конец файла:
```python
# Для Vercel
app = app
```

### Шаг 3: Деплой

```bash
npm i -g vercel
vercel login
vercel
```

### Шаг 4: Бот на другом хостинге

Задеплойте бота на Render или Railway, а Web App будет на Vercel.

---

## 📋 Чек-лист перед деплоем

- [ ] Добавлен `gunicorn` в `requirements.txt`
- [ ] Создан `Procfile` (для Render/Railway/Heroku)
- [ ] Обновлен `WEB_APP_URL` в `bot.py`
- [ ] Добавлен ваш Telegram ID в `ADMIN_IDS`
- [ ] Файл `.env` добавлен в `.gitignore` (не пушьте токены!)
- [ ] База данных инициализирована
- [ ] Протестировано локально

---

## 🔒 Безопасность

### Не храните токены в коде!

Создайте файл `.env`:
```env
BOT_TOKEN=8346882502:AAG2NZrnV6poZOx9lK3hbEUfUn75vAS1Xgo
WEB_APP_URL=https://your-domain.com
```

Добавьте в `.gitignore`:
```
.env
*.db
__pycache__/
```

Обновите `bot.py`:
```python
import os
from dotenv import load_dotenv

load_dotenv()

BOT_TOKEN = os.getenv('BOT_TOKEN')
WEB_APP_URL = os.getenv('WEB_APP_URL')
```

Добавьте в `requirements.txt`:
```
python-dotenv==1.0.0
```

На хостинге задайте переменные окружения в настройках проекта.

---

## 🔄 Автоматический деплой

После настройки, каждый `git push` будет автоматически деплоить изменения на:
- ✅ Render
- ✅ Railway  
- ✅ Vercel

---

## 📊 Мониторинг

### Render
Логи доступны в панели управления каждого сервиса.

### Railway
Во вкладке **Deployments** → **View Logs**

### PythonAnywhere
В разделе **Web** → **Log files**

---

## 🆘 Решение проблем

### Ошибка: "Application Error"
- Проверьте логи на хостинге
- Убедитесь, что все зависимости установлены
- Проверьте `Procfile` и команды запуска

### База данных не инициализируется
```bash
# Запустите вручную на хостинге
python database.py
```

### Бот не отвечает
- Проверьте, что worker/background процесс запущен
- Проверьте токен бота
- Убедитесь, что `WEB_APP_URL` обновлен

### Mini App не открывается
- Проверьте HTTPS (обязателен для Mini Apps)
- Проверьте CORS настройки в `app.py`
- Убедитесь, что веб-сервис работает

---

## 💡 Рекомендации

1. **Для начала**: Используйте **Render** - проще всего
2. **Для продакшена**: Разместите веб-сервер и бота на одной платформе
3. **Для масштабирования**: Используйте отдельные домены для API и бота
4. **Для надежности**: Настройте мониторинг и оповещения

---

## ✅ Готово!

После деплоя ваш магазин будет доступен 24/7 по ссылке!

Не забудьте:
1. Обновить `WEB_APP_URL` в коде
2. Перезапустить бота после изменений
3. Протестировать все функции в продакшене

