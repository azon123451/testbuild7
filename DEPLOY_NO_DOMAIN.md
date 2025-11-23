# 🚀 Запуск бота БЕЗ покупки домена

## ✅ Способы получить HTTPS URL бесплатно

### Способ 1: Render.com (РЕКОМЕНДУЮ!) ⭐

**Преимущества:**
- ✅ Полностью бесплатно
- ✅ Автоматический HTTPS
- ✅ URL: `https://ваше-имя.onrender.com`
- ✅ Поддержка Python/Flask
- ✅ Поддержка фоновых процессов (бот)
- ✅ Автодеплой из GitHub

**Пошаговая инструкция:**

#### Шаг 1: Загрузите код на GitHub

```bash
cd "C:\Users\htc27\OneDrive\Рабочий стол\BOT8"

git init
git add .
git commit -m "SMOKELAB Bot"
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/smokelab.git
git push -u origin main
```

#### Шаг 2: Зарегистрируйтесь на Render

1. Зайдите на https://render.com
2. Нажмите **"Get Started"**
3. Войдите через **GitHub**

#### Шаг 3: Создайте Web Service

1. Нажмите **"New +"** → **"Web Service"**
2. Выберите репозиторий `smokelab`
3. Настройки заполнятся автоматически из `render.yaml`
4. Нажмите **"Create Web Service"**

Render автоматически:
- Установит зависимости
- Запустит Flask сервер
- Даст вам URL: `https://smokelab.onrender.com`

#### Шаг 4: Создайте Background Worker для бота

1. Нажмите **"New +"** → **"Background Worker"**
2. Выберите тот же репозиторий
3. **Start Command**: `python bot.py`
4. Нажмите **"Create Background Worker"**

#### Шаг 5: Обновите URL в bot.py

В репозитории на GitHub откройте `bot.py`:

```python
# Замените:
WEB_APP_URL = 'http://localhost:5000'

# На URL от Render:
WEB_APP_URL = 'https://smokelab.onrender.com'
```

Сохраните и закоммитьте:
```bash
git add bot.py
git commit -m "Update WEB_APP_URL to Render"
git push
```

Render автоматически передеплоит!

#### ✅ Готово!

Ваш URL: `https://smokelab.onrender.com`

---

### Способ 2: Railway.app

**Преимущества:**
- ✅ Бесплатно (с лимитом 500 часов/месяц)
- ✅ URL: `https://ваше-имя.up.railway.app`
- ✅ Простой деплой

**Инструкция:**

1. Зайдите на https://railway.app
2. Войдите через GitHub
3. **"New Project"** → **"Deploy from GitHub repo"**
4. Выберите репозиторий
5. Railway автоматически задеплоит
6. Получите URL типа `https://smokelab-production.up.railway.app`

**Обновите URL в bot.py и запушьте!**

---

### Способ 3: Vercel (только для веб-части)

⚠️ **Ограничение:** Vercel не поддерживает долгоживущие процессы (бот).

**Решение:** Используйте Vercel для веб-приложения + отдельный сервис для бота.

**Инструкция:**

1. Зайдите на https://vercel.com
2. Войдите через GitHub
3. **"New Project"** → выберите репозиторий
4. Vercel автоматически задеплоит
5. Получите URL: `https://smokelab.vercel.app`

**Для бота используйте:**
- Render Background Worker
- Railway
- Или запустите локально

---

### Способ 4: PythonAnywhere

**Преимущества:**
- ✅ Бесплатно
- ✅ URL: `https://ваш-username.pythonanywhere.com`
- ✅ Специализируется на Python

**Инструкция:**

1. Зайдите на https://www.pythonanywhere.com
2. Зарегистрируйтесь (бесплатный аккаунт)
3. В консоли:
```bash
git clone https://github.com/YOUR_USERNAME/smokelab.git
cd smokelab
pip3 install --user -r requirements.txt
python3 database.py
```

4. Перейдите в **"Web"** → **"Add a new web app"**
5. Выберите **Manual configuration** → **Python 3.10**
6. В WSGI configuration file:
```python
import sys
path = '/home/ваш_username/smokelab'
if path not in sys.path:
    sys.path.append(path)

from app import app as application
```

7. Запустите бота в консоли:
```bash
python3 bot.py &
```

Ваш URL: `https://ваш-username.pythonanywhere.com`

---

### Способ 5: ngrok (для локальной разработки/теста)

⚠️ **Только для тестирования!** URL меняется при каждом запуске.

**Инструкция:**

1. Скачайте ngrok с https://ngrok.com/download
2. Зарегистрируйтесь и получите authtoken
3. Запустите ваш Flask сервер:
```bash
python app.py
```

4. В другом терминале запустите ngrok:
```bash
ngrok http 5000
```

5. Получите URL: `https://abc123.ngrok.io`
6. Обновите URL в `bot.py` и запустите бота
7. Тестируйте!

**Минусы:**
- URL меняется при каждом запуске
- Нужно держать компьютер включенным
- Только для теста

---

## 🆚 Сравнение способов

| Способ | Цена | URL | Стабильность | Сложность |
|--------|------|-----|--------------|-----------|
| **Render.com** ⭐ | Бесплатно | `smokelab.onrender.com` | ⭐⭐⭐⭐⭐ | Легко |
| Railway | Бесплатно* | `smokelab.up.railway.app` | ⭐⭐⭐⭐ | Легко |
| Vercel | Бесплатно | `smokelab.vercel.app` | ⭐⭐⭐⭐ | Средне** |
| PythonAnywhere | Бесплатно | `user.pythonanywhere.com` | ⭐⭐⭐ | Средне |
| ngrok | Бесплатно | `abc123.ngrok.io` | ⭐ | Легко |

`*` Railway - 500 часов/месяц бесплатно  
`**` Vercel - нужен отдельный сервис для бота

---

## 🎯 Моя рекомендация

### ⭐ Используйте Render.com

**Почему:**
1. ✅ Полностью бесплатно навсегда
2. ✅ Постоянный URL
3. ✅ Автоматический HTTPS
4. ✅ Поддержка веб-сервера + бота
5. ✅ Автодеплой из GitHub
6. ✅ Простая настройка (5 минут)
7. ✅ В вашем проекте уже есть `render.yaml`!

---

## 📋 Быстрый старт с Render

### 1. Загрузите на GitHub:
```bash
cd "C:\Users\htc27\OneDrive\Рабочий стол\BOT8"
git init
git add .
git commit -m "SMOKELAB"
git remote add origin https://github.com/YOUR_USERNAME/smokelab.git
git push -u origin main
```

### 2. Зайдите на Render:
https://render.com → Войти через GitHub

### 3. Создайте сервисы:
- New + → Web Service → Выберите репозиторий
- New + → Background Worker → Выберите тот же репозиторий

### 4. Получите URL:
`https://smokelab.onrender.com`

### 5. Обновите bot.py:
```python
WEB_APP_URL = 'https://smokelab.onrender.com'
```

### 6. Запушьте изменения:
```bash
git add bot.py
git commit -m "Update URL"
git push
```

### ✅ Готово!

Render автоматически обновит приложение.

---

## 🔄 Что происходит на Render

```
GitHub (ваш код)
    ↓
Render видит изменения
    ↓
Автоматически:
  1. git pull
  2. pip install -r requirements.txt
  3. python database.py (из render.yaml)
  4. gunicorn app:app (веб-сервер)
  5. python bot.py (фоновый процесс)
    ↓
Всё работает!
```

---

## 💡 Советы

### Для Render:

1. **Первый деплой занимает 5-10 минут** - это нормально
2. **Бесплатный план засыпает после 15 минут** неактивности
   - При первом запросе просыпается (занимает ~30 сек)
   - Для постоянной работы: платный план $7/месяц
3. **Логи доступны** в панели Render
4. **Автоматические обновления** при каждом git push

### Для Railway:

1. **500 часов/месяц бесплатно** (~20 дней)
2. Не засыпает
3. Быстрый деплой

### Для ngrok:

1. **Только для теста!**
2. URL меняется при каждом запуске
3. Нужно обновлять bot.py каждый раз

---

## 🐛 Решение проблем

### Render: "Build failed"

Проверьте:
- `requirements.txt` корректен
- `render.yaml` на месте
- Логи в панели Render

### Railway: "Deployment failed"

Проверьте:
- `Procfile` на месте
- Токен бота корректный

### Vercel: "Serverless Function Timeout"

Vercel не подходит для долгоживущих процессов.
Используйте Render для бота.

---

## ✅ Что у вас уже есть

В вашем проекте уже подготовлено:

- ✅ `render.yaml` - конфиг для Render
- ✅ `Procfile` - конфиг для Railway/Heroku
- ✅ `vercel.json` - конфиг для Vercel
- ✅ `requirements.txt` - зависимости
- ✅ `.gitignore` - защита токенов

**Просто загрузите на GitHub и задеплойте на Render!**

---

## 🎉 Итог

**БЕЗ домена можно!**

Используйте **Render.com**:
- Бесплатно
- URL: `https://smokelab.onrender.com`
- Работает с Telegram Mini App
- Настройка: 5 минут

**Никаких доменов, никаких VPS, никаких SSL сертификатов!**

Просто:
1. GitHub
2. Render
3. Готово! 🚀

---

## 📚 Полезные ссылки

- Render.com: https://render.com
- Railway.app: https://railway.app
- Vercel.com: https://vercel.com
- PythonAnywhere: https://pythonanywhere.com
- ngrok: https://ngrok.com

---

**Начните с Render - это проще всего! ⭐**

