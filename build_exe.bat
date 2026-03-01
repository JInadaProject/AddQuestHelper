@echo off
chcp 65001 >nul
echo ╔══════════════════════════════════════════════════╗
echo ║      L2 Quest Generator — Сборка в EXE          ║
echo ╚══════════════════════════════════════════════════╝
echo.

:: Проверяем Python
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo [ОШИБКА] Python не найден! Установите Python 3.9+ с python.org
    pause
    exit /b 1
)

echo [1/3] Установка зависимостей...
pip install PyQt5 pyinstaller --quiet
if %errorlevel% neq 0 (
    echo [ОШИБКА] Не удалось установить зависимости
    pause
    exit /b 1
)

echo [2/3] Сборка EXE...

:: Проверяем наличие иконки
if exist icon.ico (
    echo     Using icon: icon.ico
    pyinstaller --onefile --windowed --name "L2QuestGenerator" --icon "icon.ico" quest_generator.py
) else (
    echo     Icon not found, using default
    echo     To add icon: place icon.ico in tools folder
    pyinstaller --onefile --windowed --name "L2QuestGenerator" quest_generator.py
)

if %errorlevel% neq 0 (
    echo [ОШИБКА] Сборка не удалась
    pause
    exit /b 1
)

echo [3/3] Готово!
echo.
echo ✅ Файл создан: dist\L2QuestGenerator.exe
echo.
echo Можно скопировать L2QuestGenerator.exe куда угодно
echo и запускать без Python и исходников.
echo.
pause

