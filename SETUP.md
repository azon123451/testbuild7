# 🔧 Инструкция по настройке Vape Shop Bot

## Шаг 1: Получение Telegram ID

### Способ 1: Через @userinfobot
1. Откройте Telegram
2. Найдите бота [@userinfobot](https://t.me/userinfobot)
3. Отправьте ему любое сообщение
4. Бот пришлет ваш ID (например: `123456789`)

### Способ 2: Через @getmyid_bot
1. Найдите бота [@getmyid_bot](https://t.me/getmyid_bot)
2. Нажмите `/start`
3. Скопируйте ваш ID

## Шаг 2: Добавление администратора

### В файле `bot.py` (строка 20):
```python
ADMIN_IDS = [123456789]  # Замените на ваш Telegram ID
```

### В файле `app.py` (строка 14):
```python
ADMIN_IDS = [123456789]  # Замените на ваш Telegram ID
```

### Для нескольких администраторов:
```python
ADMIN_IDS = [123456789, 987654321, 555555555]
```

## Шаг 3: Настройка домена (для продакшена)

### В файле `bot.py` (строка 17-18):
```python
# WEB_APP_URL = 'http://localhost:5000'  # Закомментируйте эту строку
WEB_APP_URL = 'https://your-domain.com'  # Раскомментируйте и укажите ваш домен
```

## Шаг 4: Настройка ngrok (для локального тестирования)

1. Зарегистрируйтесь на [ngrok.com](https://ngrok.com/)
2. Скачайте и установите ngrok
3. Запустите:
```bash
ngrok http 5000
```
4. Скопируйте URL (например: `https://abc123.ngrok.io`)
5. Обновите `WEB_APP_URL` в `bot.py`:
```python
WEB_APP_URL = 'https://abc123.ngrok.io'
```

## Шаг 5: Настройка BotFather (если нужен новый бот)

1. Найдите [@BotFather](https://t.me/BotFather) в Telegram
2. Отправьте `/newbot`
3. Придумайте имя (например: "My Vape Shop")
4. Придумайте username (например: "my_vape_shop_bot")
5. Скопируйте токен
6. Вставьте токен в `bot.py` (строка 13):
```python
BOT_TOKEN = 'ваш_новый_токен'
```

## Шаг 6: Проверка установки

```bash
# Проверьте, что Python установлен
python --version

# Должно быть Python 3.8 или выше
```

## Шаг 7: Установка зависимостей

### На Windows:
Запустите `install.bat` двойным кликом

### На Linux/Mac:
```bash
pip install -r requirements.txt
```

## Шаг 8: Запуск бота

### На Windows:
Запустите `start.bat` двойным кликом

### На Linux/Mac:
```bash
python start_all.py
```

## Проверка работы

После запуска вы должны увидеть:
```
🤖 Запуск Telegram бота...
🌐 Запуск веб-сервера...
✅ База данных готова!
✅ Все сервисы запущены!
```

## Тестирование

1. Найдите вашего бота в Telegram
2. Отправьте `/start`
3. Нажмите "🛍️ Открыть магазин"
4. Если открылся магазин - всё работает! ✅

## Устранение проблем

### Проблема: "Port 5000 already in use"
**Решение:** Закройте программу, использующую порт 5000, или измените порт в `app.py`:
```python
app.run(host='0.0.0.0', port=5001, debug=True)
```

### Проблема: "Module not found"
**Решение:** Установите зависимости:
```bash
pip install -r requirements.txt
```

### Проблема: Mini App не открывается
**Решение:** 
1. Проверьте, что веб-сервер запущен
2. Проверьте `WEB_APP_URL` в `bot.py`
3. Для локального тестирования используйте ngrok

### Проблема: "У вас нет доступа к админ-панели"
**Решение:** Проверьте, что ваш Telegram ID добавлен в `ADMIN_IDS` в файлах `bot.py` и `app.py`

## Дополнительные настройки

### Изменение товаров по умолчанию
Отредактируйте `database.py`, секция `sample_products` (строки 35-75)

### Изменение категорий
Обновите список в `app.py` в функции `get_categories()` (строка 136)

### Изменение цветов и стилей
Отредактируйте `static/css/style.css`

## Деплой на сервер (продакшен)

### 1. Установите на сервер
```bash
git clone ваш_репозиторий
cd BOT8
pip install -r requirements.txt
```

### 2. Установите Gunicorn
```bash
pip install gunicorn
```

### 3. Создайте systemd сервис для Flask
```bash
sudo nano /etc/systemd/system/vape-shop-web.service
```

Содержимое:
```ini
[Unit]
Description=Vape Shop Web Server
After=network.target

[Service]
User=your_user
WorkingDirectory=/path/to/BOT8
Environment="PATH=/path/to/venv/bin"
ExecStart=/path/to/venv/bin/gunicorn -w 4 -b 0.0.0.0:5000 app:app

[Install]
WantedBy=multi-user.target
```

### 4. Создайте systemd сервис для бота
```bash
sudo nano /etc/systemd/system/vape-shop-bot.service
```

Содержимое:
```ini
[Unit]
Description=Vape Shop Telegram Bot
After=network.target

[Service]
User=your_user
WorkingDirectory=/path/to/BOT8
Environment="PATH=/path/to/venv/bin"
ExecStart=/path/to/venv/bin/python bot.py
Restart=always

[Install]
WantedBy=multi-user.target
```

### 5. Запустите сервисы
```bash
sudo systemctl daemon-reload
sudo systemctl start vape-shop-web
sudo systemctl start vape-shop-bot
sudo systemctl enable vape-shop-web
sudo systemctl enable vape-shop-bot
```

### 6. Настройте Nginx (опционально)
```bash
sudo nano /etc/nginx/sites-available/vape-shop
```

Содержимое:
```nginx
server {
    listen 80;
    server_name your-domain.com;

    location / {
        proxy_pass http://localhost:5000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
    }
}
```

```bash
sudo ln -s /etc/nginx/sites-available/vape-shop /etc/nginx/sites-enabled/
sudo nginx -t
sudo systemctl restart nginx
```

## Готово! 🎉

Ваш магазин готов к работе!

