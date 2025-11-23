# 🚀 Деплой SMOKELAB на TimeWeb Cloud VPS

## Информация о сервере
- **IP:** 72.56.80.76
- **Хостинг:** TimeWeb Cloud
- **ОС:** Ubuntu/Debian (предположительно)

## ⚠️ Важно: Нужен домен!

Telegram Mini App **требует HTTPS**. IP адрес не подойдёт!

### Варианты:
1. **Купить домен** (например: smokelab.ru) - ~200₽/год
2. **Привязать к IP** через TimeWeb панель
3. **Получить бесплатный поддомен** (например: smokelab.online)

---

## Шаг 1: Подключение к серверу

### Через SSH:
```bash
ssh root@72.56.80.76
# Введите пароль (из панели TimeWeb)
```

### Или через TimeWeb панель:
1. Зайдите в панель управления
2. Раздел "Облачные серверы"
3. Нажмите "Консоль"

---

## Шаг 2: Обновление системы и установка пакетов

```bash
# Обновление системы
sudo apt update && sudo apt upgrade -y

# Установка необходимых пакетов
sudo apt install -y python3 python3-pip python3-venv nginx git certbot python3-certbot-nginx

# Проверка версий
python3 --version  # Должна быть 3.8+
nginx -v
```

---

## Шаг 3: Создание пользователя для приложения

```bash
# Создаём пользователя (не root для безопасности)
sudo adduser smokelab
# Введите пароль и данные

# Даём права sudo (опционально)
sudo usermod -aG sudo smokelab

# Переключаемся на пользователя
su - smokelab
```

---

## Шаг 4: Загрузка кода на сервер

### Вариант A: Через Git (рекомендуется)

```bash
# Клонируем репозиторий (если есть на GitHub)
cd ~
git clone https://github.com/ваш_username/smokelab.git
cd smokelab
```

### Вариант B: Загрузка через SCP с компьютера

На вашем компьютере (Windows):
```bash
# Установите WinSCP или используйте командную строку
scp -r "C:\Users\htc27\OneDrive\Рабочий стол\BOT8" root@72.56.80.76:/home/smokelab/smokelab
```

### Вариант C: Через FTP
1. Откройте FileZilla
2. Подключитесь к `72.56.80.76`
3. Загрузите всю папку BOT8

---

## Шаг 5: Настройка Python окружения

```bash
cd /home/smokelab/smokelab

# Создаём виртуальное окружение
python3 -m venv venv

# Активируем
source venv/bin/activate

# Устанавливаем зависимости
pip install --upgrade pip
pip install -r requirements.txt
pip install gunicorn  # Для продакшена

# Инициализируем базу данных
python3 database.py
```

---

## Шаг 6: Настройка Nginx (веб-сервер)

### Создаём конфигурацию Nginx:

```bash
sudo nano /etc/nginx/sites-available/smokelab
```

**Вставьте (замените your-domain.com на ваш домен!):**

```nginx
server {
    listen 80;
    server_name your-domain.com www.your-domain.com;  # ЗАМЕНИТЕ!

    location / {
        proxy_pass http://127.0.0.1:5000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
        
        # Для WebSocket (если понадобится)
        proxy_http_version 1.1;
        proxy_set_header Upgrade $http_upgrade;
        proxy_set_header Connection "upgrade";
    }

    # Статические файлы
    location /static {
        alias /home/smokelab/smokelab/static;
        expires 30d;
    }

    location /uploads {
        alias /home/smokelab/smokelab/static/uploads;
        expires 30d;
    }
}
```

**Сохраните:** `Ctrl+O`, `Enter`, `Ctrl+X`

### Активируем конфигурацию:

```bash
# Создаём симлинк
sudo ln -s /etc/nginx/sites-available/smokelab /etc/nginx/sites-enabled/

# Удаляем дефолтный сайт
sudo rm /etc/nginx/sites-enabled/default

# Проверяем конфигурацию
sudo nginx -t

# Перезапускаем Nginx
sudo systemctl restart nginx
sudo systemctl enable nginx
```

---

## Шаг 7: Настройка домена

### В панели TimeWeb:

1. Зайдите в **"Домены"** → **"Мои домены"**
2. Если домена нет - купите
3. Настройте **A-запись**:
   - Тип: `A`
   - Имя: `@` (или `smokelab` для поддомена)
   - Значение: `72.56.80.76`
   - TTL: `3600`
4. Добавьте запись для `www`:
   - Тип: `A`
   - Имя: `www`
   - Значение: `72.56.80.76`

**Ожидание:** DNS обновляется 5-60 минут.

### Проверка:
```bash
ping your-domain.com
# Должен пинговаться 72.56.80.76
```

---

## Шаг 8: Установка SSL сертификата (HTTPS)

```bash
# Получаем бесплатный SSL от Let's Encrypt
sudo certbot --nginx -d your-domain.com -d www.your-domain.com

# Следуйте инструкциям:
# - Введите email
# - Согласитесь с Terms of Service
# - Выберите "2: Redirect" (перенаправлять HTTP на HTTPS)
```

**Certbot автоматически настроит HTTPS и добавит автообновление!**

### Проверка:
```bash
# Откройте в браузере
https://your-domain.com
# Должен быть зелёный замочек 🔒
```

---

## Шаг 9: Создание systemd сервиса для Flask

```bash
sudo nano /etc/systemd/system/smokelab-web.service
```

**Вставьте:**

```ini
[Unit]
Description=SMOKELAB Flask Web Application
After=network.target

[Service]
Type=simple
User=smokelab
WorkingDirectory=/home/smokelab/smokelab
Environment="PATH=/home/smokelab/smokelab/venv/bin"
ExecStart=/home/smokelab/smokelab/venv/bin/gunicorn -w 4 -b 127.0.0.1:5000 app:app --access-logfile /var/log/smokelab-web.log --error-logfile /var/log/smokelab-web-error.log
Restart=always
RestartSec=10

[Install]
WantedBy=multi-user.target
```

**Сохраните и запустите:**

```bash
# Создаём лог файлы
sudo touch /var/log/smokelab-web.log /var/log/smokelab-web-error.log
sudo chown smokelab:smokelab /var/log/smokelab-web*.log

# Перезагружаем systemd
sudo systemctl daemon-reload

# Запускаем сервис
sudo systemctl start smokelab-web
sudo systemctl enable smokelab-web

# Проверяем статус
sudo systemctl status smokelab-web
```

---

## Шаг 10: Создание systemd сервиса для Telegram бота

```bash
sudo nano /etc/systemd/system/smokelab-bot.service
```

**Вставьте:**

```ini
[Unit]
Description=SMOKELAB Telegram Bot
After=network.target

[Service]
Type=simple
User=smokelab
WorkingDirectory=/home/smokelab/smokelab
Environment="PATH=/home/smokelab/smokelab/venv/bin"
ExecStart=/home/smokelab/smokelab/venv/bin/python3 bot.py
Restart=always
RestartSec=10

[Install]
WantedBy=multi-user.target
```

**Сохраните и запустите:**

```bash
sudo systemctl daemon-reload
sudo systemctl start smokelab-bot
sudo systemctl enable smokelab-bot

# Проверяем статус
sudo systemctl status smokelab-bot
```

---

## Шаг 11: Обновление URL в bot.py

**НА СЕРВЕРЕ:**

```bash
cd /home/smokelab/smokelab
nano bot.py
```

**Найдите и замените:**

```python
# Было:
WEB_APP_URL = 'http://localhost:5000'

# Стало:
WEB_APP_URL = 'https://your-domain.com'  # Ваш домен с HTTPS!
```

**Сохраните и перезапустите бота:**

```bash
sudo systemctl restart smokelab-bot
```

---

## Шаг 12: Настройка файрвола (опционально, но рекомендуется)

```bash
# Включаем UFW
sudo ufw allow 22/tcp      # SSH
sudo ufw allow 80/tcp      # HTTP
sudo ufw allow 443/tcp     # HTTPS
sudo ufw enable

# Проверяем
sudo ufw status
```

---

## ✅ Проверка работы

### 1. Проверьте веб-сервер:
```bash
curl https://your-domain.com
# Должен вернуть HTML страницу
```

### 2. Проверьте API:
```bash
curl https://your-domain.com/api/products
# Должен вернуть JSON с товарами
```

### 3. Проверьте бота в Telegram:
- Найдите бота
- Отправьте `/start`
- Нажмите "🛍️ Открыть магазин"
- Должен открыться Mini App!

---

## 📊 Управление сервисами

### Просмотр логов:

```bash
# Логи веб-сервера
sudo journalctl -u smokelab-web -f

# Логи бота
sudo journalctl -u smokelab-bot -f

# Логи Nginx
sudo tail -f /var/log/nginx/access.log
sudo tail -f /var/log/nginx/error.log
```

### Перезапуск сервисов:

```bash
# Перезапустить веб-сервер
sudo systemctl restart smokelab-web

# Перезапустить бота
sudo systemctl restart smokelab-bot

# Перезапустить Nginx
sudo systemctl restart nginx
```

### Остановка сервисов:

```bash
sudo systemctl stop smokelab-web
sudo systemctl stop smokelab-bot
```

---

## 🔄 Обновление кода

### Если код на GitHub:

```bash
cd /home/smokelab/smokelab
git pull origin main

# Активируем окружение
source venv/bin/activate

# Обновляем зависимости (если изменились)
pip install -r requirements.txt

# Перезапускаем сервисы
sudo systemctl restart smokelab-web
sudo systemctl restart smokelab-bot
```

### Если загружаете вручную:
1. Загрузите новые файлы через SCP/FTP
2. Перезапустите сервисы

---

## 🐛 Решение проблем

### Проблема: "502 Bad Gateway"

```bash
# Проверьте работает ли Flask
sudo systemctl status smokelab-web

# Проверьте логи
sudo journalctl -u smokelab-web -n 50

# Попробуйте запустить вручную
cd /home/smokelab/smokelab
source venv/bin/activate
python3 app.py
```

### Проблема: Бот не отвечает

```bash
# Проверьте статус
sudo systemctl status smokelab-bot

# Проверьте логи
sudo journalctl -u smokelab-bot -n 50

# Проверьте токен
cat bot.py | grep BOT_TOKEN
```

### Проблема: SSL не работает

```bash
# Попробуйте получить сертификат заново
sudo certbot --nginx -d your-domain.com --force-renewal
```

### Проблема: "Permission denied"

```bash
# Дайте права на папку
sudo chown -R smokelab:smokelab /home/smokelab/smokelab
sudo chmod -R 755 /home/smokelab/smokelab
```

---

## 📝 Резервное копирование

### Создание бэкапа:

```bash
# Создаём директорию для бэкапов
mkdir -p ~/backups

# Бэкап базы данных
cp ~/smokelab/shop.db ~/backups/shop_$(date +%Y%m%d_%H%M%S).db

# Бэкап загруженных изображений
tar -czf ~/backups/uploads_$(date +%Y%m%d_%H%M%S).tar.gz ~/smokelab/static/uploads/

# Автоматический бэкап (добавить в crontab)
crontab -e
# Добавить строку:
# 0 3 * * * cp ~/smokelab/shop.db ~/backups/shop_$(date +\%Y\%m\%d).db
```

---

## 🔒 Безопасность

### Рекомендации:

1. **Не используйте root** для запуска приложения ✅
2. **Включите файрвол** (UFW) ✅
3. **Используйте HTTPS** (SSL) ✅
4. **Регулярно обновляйте систему:**
   ```bash
   sudo apt update && sudo apt upgrade -y
   ```
5. **Смените стандартный SSH порт** (опционально):
   ```bash
   sudo nano /etc/ssh/sshd_config
   # Измените Port 22 на Port 2222
   sudo systemctl restart sshd
   ```
6. **Настройте автоматическое обновление SSL:**
   ```bash
   sudo certbot renew --dry-run  # Проверка
   # Certbot сам настраивает cron для обновления
   ```

---

## 📊 Мониторинг

### Установка Htop (мониторинг ресурсов):

```bash
sudo apt install htop
htop  # Запустить
```

### Проверка использования диска:

```bash
df -h
du -sh /home/smokelab/smokelab/*
```

### Проверка памяти:

```bash
free -h
```

---

## ✅ Чек-лист деплоя

- [ ] Сервер обновлён и настроен
- [ ] Python 3.8+ установлен
- [ ] Код загружен на сервер
- [ ] Виртуальное окружение создано
- [ ] Зависимости установлены
- [ ] База данных инициализирована
- [ ] Nginx установлен и настроен
- [ ] Домен привязан к IP
- [ ] SSL сертификат установлен
- [ ] Systemd сервисы созданы и запущены
- [ ] WEB_APP_URL обновлён в bot.py
- [ ] Бот отвечает в Telegram
- [ ] Mini App открывается
- [ ] Файрвол настроен

---

## 🎉 Готово!

Ваш магазин **SMOKELAB** теперь работает 24/7 на адресе:

**https://your-domain.com**

Используйте этот URL в боте!

---

## 📞 Полезные контакты

- Поддержка TimeWeb: https://timeweb.cloud/support
- Документация Let's Encrypt: https://letsencrypt.org/
- Документация Nginx: https://nginx.org/ru/docs/

---

**Успешного запуска! 🚀**

