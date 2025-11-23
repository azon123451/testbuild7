# 📦 Быстрый деплой через GitHub

## Шаг 1: Создайте репозиторий на GitHub

1. Зайдите на [github.com](https://github.com)
2. Нажмите **"+"** → **"New repository"**
3. Заполните:
   - **Repository name**: `vape-shop-bot` (или любое другое имя)
   - **Description**: `Telegram Mini App магазин вейпов`
   - **Public** или **Private** (на ваш выбор)
   - НЕ добавляйте README, .gitignore, license (у нас уже есть)
4. Нажмите **"Create repository"**

## Шаг 2: Загрузите код в репозиторий

Откройте терминал в папке проекта и выполните:

```bash
# Инициализация Git (если еще не сделано)
git init

# Добавьте все файлы
git add .

# Создайте первый коммит
git commit -m "Initial commit: Vape Shop Bot with Mini App"

# Подключите удаленный репозиторий (замените YOUR_USERNAME и REPO_NAME)
git remote add origin https://github.com/YOUR_USERNAME/REPO_NAME.git

# Отправьте код на GitHub
git branch -M main
git push -u origin main
```

### Пример:
```bash
git remote add origin https://github.com/ivanov/vape-shop-bot.git
git push -u origin main
```

## Шаг 3: Получите URL вашего репозитория

После загрузки ваш код будет доступен по адресу:
```
https://github.com/YOUR_USERNAME/REPO_NAME
```

## Шаг 4: Выберите платформу для хостинга

⚠️ **Важно**: GitHub сам по себе не запускает ваше приложение! Нужна платформа для хостинга.

### Рекомендуемые варианты:

#### ⭐ Вариант 1: Render (ЛУЧШИЙ)
1. Зайдите на [render.com](https://render.com)
2. Войдите через GitHub
3. Нажмите **"New +"** → **"Web Service"**
4. Выберите ваш репозиторий `vape-shop-bot`
5. Настройки заполнятся автоматически из `render.yaml`
6. Нажмите **"Create Web Service"**
7. Повторите для **"Background Worker"** (для бота)

**Готово!** Render автоматически:
- Установит зависимости
- Инициализирует базу данных
- Запустит веб-сервер и бота
- Даст вам URL типа: `https://vape-shop-web.onrender.com`

#### 🚂 Вариант 2: Railway
1. Зайдите на [railway.app](https://railway.app)
2. Войдите через GitHub
3. **"New Project"** → **"Deploy from GitHub repo"**
4. Выберите ваш репозиторий
5. Railway автоматически задеплоит приложение

#### 🐍 Вариант 3: PythonAnywhere
Смотрите подробную инструкцию в [DEPLOY.md](DEPLOY.md)

## Шаг 5: Обновите URL в боте

После деплоя вы получите URL (например: `https://vape-shop-web.onrender.com`)

1. Откройте `bot.py`
2. Найдите строку 17:
```python
WEB_APP_URL = 'http://localhost:5000'
```
3. Замените на ваш URL:
```python
WEB_APP_URL = 'https://vape-shop-web.onrender.com'
```
4. Сохраните и закоммитьте:
```bash
git add bot.py
git commit -m "Update WEB_APP_URL to production"
git push
```

Хостинг автоматически перезапустит приложение с новым URL.

## Шаг 6: Проверка

1. Найдите вашего бота в Telegram
2. Отправьте `/start`
3. Нажмите **"🛍️ Открыть магазин"**
4. Если магазин открылся - всё работает! ✅

## 🔄 Обновление кода

Когда вы изменили код локально:

```bash
# Сохраните изменения
git add .
git commit -m "Описание изменений"
git push

# Хостинг автоматически обновит приложение!
```

## 📋 Полезные команды Git

```bash
# Проверить статус
git status

# Посмотреть историю
git log --oneline

# Отменить последний коммит (если не запушили)
git reset --soft HEAD~1

# Посмотреть изменения
git diff

# Создать новую ветку
git checkout -b feature/new-feature

# Переключиться на main
git checkout main

# Слить ветку в main
git merge feature/new-feature
```

## 🔒 Безопасность

### НЕ загружайте токены на GitHub!

Перед первым коммитом убедитесь, что `.gitignore` содержит:
```
.env
*.db
__pycache__/
*.pyc
```

### Если случайно загрузили токен:

1. **Немедленно** сгенерируйте новый токен у @BotFather:
   ```
   /token
   /revoke
   ```

2. Удалите токен из кода и используйте переменные окружения

3. Очистите историю Git (если нужно):
   ```bash
   git filter-branch --force --index-filter \
   "git rm --cached --ignore-unmatch bot.py" \
   --prune-empty --tag-name-filter cat -- --all
   ```

## 💡 Советы

1. **Делайте коммиты часто** - легче откатиться при проблемах
2. **Пишите понятные сообщения коммитов**:
   - ✅ "Добавлена категория 'Соли' в магазин"
   - ❌ "update"
3. **Используйте ветки** для больших изменений
4. **Тестируйте локально** перед push в main

## 🆘 Решение проблем

### "Permission denied (publickey)"
```bash
# Используйте HTTPS вместо SSH
git remote set-url origin https://github.com/YOUR_USERNAME/REPO_NAME.git
```

### "Updates were rejected"
```bash
# Сначала получите изменения с GitHub
git pull origin main --rebase
git push
```

### "fatal: not a git repository"
```bash
# Инициализируйте Git
git init
```

## 📚 Дополнительно

- [Полная инструкция по деплою](DEPLOY.md)
- [Документация Git](https://git-scm.com/doc)
- [GitHub Guides](https://guides.github.com/)

---

**Готово! Ваш магазин в облаке! ☁️**

