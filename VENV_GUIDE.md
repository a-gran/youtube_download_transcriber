# Руководство по виртуальному окружению

## 📦 Что такое виртуальное окружение?

Виртуальное окружение (venv) - это изолированная среда Python с собственными пакетами, которая не влияет на системную установку Python.

**Преимущества:**
- ✅ Изолированные зависимости для каждого проекта
- ✅ Нет конфликтов между проектами
- ✅ Легко воспроизвести окружение на другом компьютере
- ✅ Безопасное тестирование новых пакетов

---

## 🚀 Быстрый старт

### Windows

```bash
# Активировать окружение
activate.bat

# Или вручную
.venv\Scripts\activate.bat
```

### Linux/Mac

```bash
# Активировать окружение
source activate.sh

# Или вручную
source .venv/bin/activate
```

---

## 📋 Подробная инструкция

### 1. Создание виртуального окружения

**Окружение уже создано в папке `.venv`!**

Если нужно пересоздать:

```bash
# Удалить старое окружение
rm -rf .venv  # Linux/Mac
rmdir /s .venv  # Windows

# Создать новое
python -m venv .venv
```

---

### 2. Активация окружения

#### Windows (PowerShell)
```powershell
.venv\Scripts\Activate.ps1
```

#### Windows (CMD)
```cmd
.venv\Scripts\activate.bat
```

#### Linux/Mac
```bash
source .venv/bin/activate
```

**Признаки активации:**
- В начале строки терминала появится `(.venv)`
- Команда `which python` (Linux/Mac) или `where python` (Windows) покажет путь внутри `.venv`

---

### 3. Проверка окружения

```bash
# Проверка версии Python
python --version

# Проверка расположения Python
which python  # Linux/Mac
where python  # Windows

# Список установленных пакетов
pip list

# Проверка конкретного пакета
pip show openai-whisper
```

---

### 4. Установка зависимостей

**Зависимости уже установлены!**

Если нужно переустановить:

```bash
# Активировать окружение
source .venv/bin/activate  # Linux/Mac
.venv\Scripts\activate.bat  # Windows

# Установить зависимости
pip install openai-whisper yt-dlp "numpy>=1.20.0,<2.0.0"

# Или из файла
pip install -r requirements-minimal.txt
```

---

### 5. Запуск программы

**В активированном окружении:**

```bash
# ООП версия
python main.py

# Простая версия
python youtube_to_text_whisper.py
```

---

### 6. Деактивация окружения

```bash
deactivate
```

После деактивации `(.venv)` исчезнет из строки терминала.

---

## 📁 Структура виртуального окружения

```
.venv/
├── Scripts/           # (Windows) Исполняемые файлы
│   ├── python.exe     # Интерпретатор Python
│   ├── pip.exe        # Менеджер пакетов
│   └── activate.bat   # Скрипт активации
├── bin/               # (Linux/Mac) Исполняемые файлы
│   ├── python         # Интерпретатор Python
│   ├── pip            # Менеджер пакетов
│   └── activate       # Скрипт активации
├── Lib/               # Библиотеки Python
│   └── site-packages/ # Установленные пакеты
└── pyvenv.cfg         # Конфигурация окружения
```

---

## 🔧 Полезные команды

### Просмотр пакетов

```bash
# Все установленные пакеты
pip list

# Только основные (без зависимостей)
pip list --not-required

# Устаревшие пакеты
pip list --outdated
```

### Обновление пакетов

```bash
# Обновить pip
python -m pip install --upgrade pip

# Обновить конкретный пакет
pip install --upgrade yt-dlp

# Обновить все пакеты (осторожно!)
pip list --outdated --format=freeze | grep -v '^\-e' | cut -d = -f 1 | xargs -n1 pip install -U
```

### Экспорт зависимостей

```bash
# Создать requirements.txt со всеми установленными пакетами
pip freeze > requirements-full.txt

# Только основные зависимости (вручную)
pip list --not-required
```

---

## ⚠️ Частые проблемы

### Проблема 1: Окружение не активируется (Windows PowerShell)

**Ошибка:**
```
execution of scripts is disabled on this system
```

**Решение:**
```powershell
# Запустить PowerShell от администратора
Set-ExecutionPolicy RemoteSigned -Scope CurrentUser

# Или использовать CMD вместо PowerShell
```

---

### Проблема 2: Python не найден после активации

**Симптомы:** `python: command not found`

**Решение:**
```bash
# Убедитесь, что окружение активировано
# Должно быть (.venv) в начале строки

# Попробуйте переактивировать
deactivate
source .venv/bin/activate  # Linux/Mac
.venv\Scripts\activate.bat  # Windows
```

---

### Проблема 3: Неправильная версия Python

**Решение:**
```bash
# Пересоздать окружение с нужной версией
python3.9 -m venv .venv  # Linux/Mac
py -3.9 -m venv .venv    # Windows
```

---

### Проблема 4: Нехватка места на диске

**Решение:**
```bash
# Удалить кэш pip
pip cache purge

# Удалить старые установки
pip uninstall -y <package_name>

# Освободить место
du -sh .venv  # Linux/Mac
```

---

## 🎯 Лучшие практики

1. **Всегда активируйте окружение** перед работой с проектом
2. **Не коммитьте .venv в Git** (уже добавлено в .gitignore)
3. **Обновляйте requirements.txt** при установке новых пакетов
4. **Используйте одну версию Python** для всего проекта
5. **Регулярно обновляйте pip**: `python -m pip install --upgrade pip`

---

## 📊 Полезная информация

### Размер окружения

```bash
# Linux/Mac
du -sh .venv

# Windows (PowerShell)
(Get-ChildItem .venv -Recurse | Measure-Object -Property Length -Sum).Sum / 1GB
```

**Ожидаемый размер:** ~2-5 GB (зависит от модели Whisper)

### Версии пакетов

```bash
# Проверить версию конкретного пакета
pip show openai-whisper | grep Version

# Проверить все версии основных пакетов
pip list | grep -E "whisper|yt-dlp|numpy"
```

---

## 🆘 Дополнительная помощь

### Переустановка окружения

Если что-то пошло не так:

```bash
# 1. Деактивировать текущее окружение
deactivate

# 2. Удалить старое окружение
rm -rf .venv  # Linux/Mac
rmdir /s /q .venv  # Windows

# 3. Создать новое окружение
python -m venv .venv

# 4. Активировать
source .venv/bin/activate  # Linux/Mac
.venv\Scripts\activate.bat  # Windows

# 5. Обновить pip
python -m pip install --upgrade pip

# 6. Установить зависимости
pip install openai-whisper yt-dlp "numpy>=1.20.0,<2.0.0"
```

---

## 🔗 Полезные ссылки

- [Официальная документация venv](https://docs.python.org/3/library/venv.html)
- [Руководство по pip](https://pip.pypa.io/en/stable/)
- [Виртуальные окружения Python (RealPython)](https://realpython.com/python-virtual-environments-a-primer/)

---

**Версия документа:** 1.0
**Последнее обновление:** 2025-01-XX