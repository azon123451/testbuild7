# 🌐 Использование GitHub Pages для получения URL

## ⚠️ Важно понимать

**GitHub Pages** = только статические файлы (HTML, CSS, JS)  
**Не работает:** Python, Flask, базы данных

## Архитектура с разделением

```
┌─────────────────────────────────────────┐
│  GitHub Pages                           │
│  URL: username.github.io/smokelab       │
│                                         │
│  ├── index.html (магазин)              │
│  ├── admin.html (админка)              │
│  ├── static/css/style.css              │
│  └── static/js/                         │
│      ├── shop.js ─────────┐            │
│      └── admin.js ────────┤            │
└───────────────────────────┼────────────┘
                            │
                     Запросы к API
                            │
                            ↓
┌─────────────────────────────────────────┐
│  TimeWeb VPS (72.56.80.76)              │
│  Нужен домен: api.your-domain.com       │
│                                         │
│  ├── app.py (Flask API)                 │
│  ├── bot.py (Telegram Bot)              │
│  └── База данных                        │
└─────────────────────────────────────────┘
```

---

## 🚀 Пошаговая инструкция

### Шаг 1: Создайте отдельный репозиторий для frontend

```bash
# На вашем компьютере
cd "C:\Users\htc27\OneDrive\Рабочий стол"
mkdir smokelab-frontend
cd smokelab-frontend
```

### Шаг 2: Скопируйте нужные файлы

Скопируйте из папки BOT8:

```
smokelab-frontend/
├── index.html          # Переименовать shop.html → index.html
├── admin.html          # Скопировать как есть
└── static/
    ├── css/
    │   └── style.css
    └── js/
        ├── shop.js     # НУЖНО ИЗМЕНИТЬ!
        └── admin.js    # НУЖНО ИЗМЕНИТЬ!
```

**Команды для копирования:**

```bash
# В PowerShell
cd "C:\Users\htc27\OneDrive\Рабочий стол\smokelab-frontend"

# Копируем файлы
copy "..\BOT8\templates\shop.html" "index.html"
copy "..\BOT8\templates\admin.html" "admin.html"

# Создаём структуру папок
mkdir static\css
mkdir static\js

# Копируем статику
copy "..\BOT8\static\css\style.css" "static\css\style.css"
copy "..\BOT8\static\js\shop.js" "static\js\shop.js"
copy "..\BOT8\static\js\admin.js" "static\js\admin.js"
```

### Шаг 3: Измените пути в HTML файлах

#### В `index.html`:

Найдите:
```html
<link rel="stylesheet" href="/static/css/style.css">
<script src="/static/js/shop.js"></script>
```

Замените на:
```html
<link rel="stylesheet" href="static/css/style.css">
<script src="static/js/shop.js"></script>
```

#### В `admin.html`:

Найдите:
```html
<link rel="stylesheet" href="/static/css/style.css">
<script src="/static/js/admin.js"></script>
```

Замените на:
```html
<link rel="stylesheet" href="static/css/style.css">
<script src="static/js/admin.js"></script>
```

### Шаг 4: Измените API URL в JS файлах

#### В `static/js/shop.js`:

Найдите:
```javascript
const API_URL = window.location.origin;
```

Замените на (укажите ваш домен или IP):
```javascript
// ВАЖНО: Замените на ваш домен с TimeWeb VPS!
const API_URL = 'https://api.your-domain.com';  
// ИЛИ если есть домен с SSL:
// const API_URL = 'https://your-domain.com';
// ИЛИ временно для теста (НЕ работает в Telegram!):
// const API_URL = 'http://72.56.80.76:5000';
```

#### В `static/js/admin.js`:

Найдите:
```javascript
const API_URL = window.location.origin;
```

Замените на:
```javascript
const API_URL = 'https://api.your-domain.com';
```

### Шаг 5: Загрузите на GitHub

```bash
cd "C:\Users\htc27\OneDrive\Рабочий стол\smokelab-frontend"

git init
git add .
git commit -m "SMOKELAB Frontend"
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/smokelab-frontend.git
git push -u origin main
```

### Шаг 6: Включите GitHub Pages

1. Зайдите в репозиторий на GitHub
2. **Settings** → **Pages**
3. **Source**: Deploy from a branch
4. **Branch**: `main` → `/ (root)`
5. **Save**

**Подождите 2-5 минут**

Ваш сайт будет доступен:  
`https://YOUR_USERNAME.github.io/smokelab-frontend/`

### Шаг 7: Настройте CORS на backend (TimeWeb VPS)

На вашем сервере в файле `app.py` проверьте CORS:

```python
from flask_cors import CORS

app = Flask(__name__)
CORS(app, origins=[
    'https://YOUR_USERNAME.github.io',
    'https://t.me'  # Для Telegram
])
```

### Шаг 8: Обновите URL в Telegram боте

В `bot.py` на сервере:

```python
# Укажите URL GitHub Pages
WEB_APP_URL = 'https://YOUR_USERNAME.github.io/smokelab-frontend/'
```

Перезапустите бота:
```bash
sudo systemctl restart smokelab-bot
```

---

## ⚠️ Проблемы такого подхода

### 1. **Нужен домен с HTTPS для backend**

GitHub Pages даёт URL с HTTPS, но **ваш backend (API) тоже должен быть на HTTPS!**

Telegram блокирует смешанный контент (HTTPS → HTTP).

**Решение:** На TimeWeb VPS нужен домен с SSL сертификатом.

### 2. **CORS проблемы**

Браузер может блокировать запросы с GitHub Pages на ваш сервер.

**Решение:** Правильно настроить CORS в app.py (уже есть).

### 3. **Загрузка изображений не работает**

Drag & Drop загрузка в админке не будет работать с GitHub Pages.

**Решение:** 
- Админка должна быть на TimeWeb VPS
- Или использовать внешний сервис (Cloudinary, ImgBB)

### 4. **Сложность обновления**

Нужно обновлять два репозитория (frontend и backend).

---

## ✅ Рекомендация

**Лучше всё на TimeWeb VPS с доменом:**

```
https://smokelab.your-domain.com
├── Frontend (templates/)
├── Backend (API)
└── Bot
```

**Преимущества:**
- ✅ Один домен
- ✅ Нет CORS проблем
- ✅ Админка работает полностью
- ✅ Проще обновлять
- ✅ Быстрее (нет кросс-доменных запросов)

**Недостатки GitHub Pages подхода:**
- ❌ Нужно два домена (frontend + backend)
- ❌ Сложная настройка CORS
- ❌ Админка не работает полностью
- ❌ Два репозитория для обновления

---

## 💰 Цены на домены

**Где купить домен дёшево:**

1. **REG.RU**
   - `.ru` - от 150₽/год
   - `.site` - от 99₽/год
   
2. **Timeweb** (у вас уже есть аккаунт!)
   - `.ru` - от 199₽/год
   - `.online` - от 99₽/год
   
3. **NameCheap**
   - `.online` - от $0.99/год
   - `.site` - от $0.99/год

**Бесплатные домены:**
- Freenom (.tk, .ml, .ga) - НО Telegram может блокировать
- nic.eu.org - бесплатный поддомен

---

## 📊 Сравнение вариантов

### Вариант 1: Всё на TimeWeb VPS ⭐ РЕКОМЕНДУЮ

```
Плюсы:
✅ Один домен
✅ Нет CORS
✅ Всё работает
✅ Проще деплой
✅ Одна команда обновления

Минусы:
❌ Нужен домен (~200₽/год)
```

### Вариант 2: Frontend на GitHub Pages

```
Плюсы:
✅ Бесплатный URL от GitHub
✅ Автоматический HTTPS
✅ CDN от GitHub

Минусы:
❌ Нужен домен для backend ВСЁ РАВНО
❌ CORS проблемы
❌ Админка не работает
❌ Сложнее настройка
❌ Два репозитория
```

---

## 🎯 Мой совет

**Купите домен за 200₽** и разместите всё на TimeWeb VPS.

Это:
- Проще в настройке
- Надёжнее
- Профессиональнее
- Быстрее работает

**GitHub используйте только для хранения кода!**

---

## 📝 Если всё же хотите GitHub Pages

Следуйте инструкции выше, НО:

1. **Обязательно купите домен** для backend API
2. Настройте SSL на TimeWeb VPS
3. Измените `API_URL` в JS файлах
4. Настройте CORS в app.py
5. Админку оставьте на VPS (не выкладывайте на GitHub Pages)

---

## 🆘 Нужна помощь?

Если решите использовать GitHub Pages - дайте знать, помогу:
- Настроить CORS
- Поправить пути в файлах
- Решить проблемы с API

Если купите домен - следуйте **DEPLOY_TIMEWEB.md** - там всё пошагово!

---

**Вывод:** GitHub Pages даёт бесплатный URL, но вам **ВСЁ РАВНО нужен домен** для backend API. Поэтому проще сразу всё на одном домене! 🎯

