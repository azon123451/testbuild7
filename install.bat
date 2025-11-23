@echo off
chcp 65001 >nul
echo ========================================
echo 📦 Установка зависимостей
echo ========================================
echo.

python -m pip install --upgrade pip
pip install -r requirements.txt

echo.
echo ========================================
echo ✅ Установка завершена!
echo ========================================
echo.
echo Теперь запустите start.bat для запуска бота
echo.

pause

