# Зависимости проекта

## 📦 Обзор

Проект использует минимальное количество внешних зависимостей для простоты установки и поддержки.

---

## ✅ Обязательные зависимости

### 1. OpenAI Whisper (`openai-whisper`)

**Версия:** >=20231117
**Назначение:** Распознавание речи с помощью нейронной сети
**Используется в:**
- [transcribers.py](transcribers.py:6) - WhisperTranscriber класс
- [youtube_to_text_whisper.py](youtube_to_text_whisper.py:12) - функция transcribe_with_whisper

**Установка:**
```bash
pip install openai-whisper
```

**Автоматически устанавливает:**
- torch (PyTorch)
- torchaudio
- numpy
- tqdm
- numba
- tiktoken
- ffmpeg-python
- more-itertools

---

### 2. yt-dlp (`yt-dlp`)

**Версия:** >=2023.12.30
**Назначение:** Скачивание видео и аудио с YouTube
**Используется в:**
- [downloaders.py](downloaders.py:8) - YouTubeDownloader класс
- [youtube_to_text_whisper.py](youtube_to_text_whisper.py:13) - функция download_youtube_video

**Установка:**
```bash
pip install yt-dlp
```

**Автоматически устанавливает:**
- requests
- certifi
- mutagen
- pycryptodomex
- websockets
- brotli

---

### 3. NumPy (`numpy`)

**Версия:** >=1.20.0,<2.0.0
**Назначение:** Библиотека для работы с массивами (требуется для Whisper)
**ВАЖНО:** Версия **ДОЛЖНА** быть < 2.0.0 для совместимости с Whisper

**Установка:**
```bash
pip install "numpy>=1.20.0,<2.0.0"
```

**Примечание:** Если уже установлена numpy 2.x, сначала удалите её:
```bash
pip uninstall numpy
pip install "numpy>=1.20.0,<2.0.0"
```

---

## 🐍 Стандартная библиотека Python

Следующие модули входят в стандартную библиотеку Python и **НЕ требуют установки:**

| Модуль | Назначение | Используется в |
|--------|-----------|----------------|
| `os` | Работа с файловой системой | Все файлы |
| `sys` | Системные параметры | main.py, youtube_to_text_whisper.py |
| `re` | Регулярные выражения | file_manager.py, youtube_to_text_whisper.py |
| `time` | Работа со временем | file_manager.py |
| `tempfile` | Временные файлы | processor.py, youtube_to_text_whisper.py |
| `shutil` | Операции с файлами | file_manager.py, youtube_to_text_whisper.py |
| `abc` | Абстрактные базовые классы | interfaces.py |
| `typing` | Аннотации типов | Все файлы |
| `dataclasses` | Датаклассы | models.py |

---

## 🖥️ Системные требования

### Python

**Минимальная версия:** Python 3.8+
**Рекомендуемая версия:** Python 3.9 - 3.11

**Проверка версии:**
```bash
python --version
```

---

### FFmpeg

**Статус:** Обязательно
**Назначение:** Объединение видео и аудио потоков, конвертация форматов

**Проверка установки:**
```bash
ffmpeg -version
```

**Установка:**

#### Windows
1. Скачайте: https://www.gyan.dev/ffmpeg/builds/
2. Распакуйте архив
3. Добавьте путь к `bin` папке в PATH
4. Перезапустите терминал

#### Linux (Ubuntu/Debian)
```bash
sudo apt update
sudo apt install ffmpeg
```

#### macOS
```bash
brew install ffmpeg
```

---

## 📥 Варианты установки

### Вариант 1: Полная установка (рекомендуется)

```bash
pip install -r requirements.txt
```

**Устанавливает:** Все основные зависимости с подробными комментариями

---

### Вариант 2: Минимальная установка

```bash
pip install -r requirements-minimal.txt
```

**Устанавливает:** Только необходимый минимум без комментариев

---

### Вариант 3: Ручная установка

```bash
pip install openai-whisper yt-dlp "numpy>=1.20.0,<2.0.0"
```

**Подходит для:** Опытных пользователей

---

## 🔧 Опциональные зависимости

### Для разработки

```bash
# Тестирование
pip install pytest pytest-cov

# Форматирование кода
pip install black

# Линтеры
pip install flake8 pylint

# Проверка типов
pip install mypy
```

### Для ускорения на GPU

```bash
# CUDA 11.8
pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu118

# CUDA 12.1
pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu121
```

---

## 💾 Требования к диску

### Модели Whisper

| Модель | Размер | Точность | Скорость |
|--------|--------|----------|----------|
| tiny | ~75 MB | Низкая | Очень быстро |
| base | ~150 MB | Средняя | Быстро ✅ |
| small | ~500 MB | Хорошая | Средне |
| medium | ~1.5 GB | Очень хорошая | Медленно |
| large | ~3 GB | Отличная | Очень медленно |

**Рекомендация:** Модель `base` - оптимальный баланс качества и скорости

**Место хранения:**
- Windows: `%USERPROFILE%\.cache\whisper\`
- Linux/Mac: `~/.cache/whisper/`

---

## 🔍 Проверка установленных пакетов

```bash
# Просмотр всех установленных пакетов
pip list

# Проверка конкретных пакетов
pip show openai-whisper
pip show yt-dlp
pip show numpy

# Поиск по имени
pip list | grep whisper
```

---

## ⚠️ Частые проблемы

### Проблема 1: Конфликт версий NumPy

**Симптомы:**
```
ERROR: pip's dependency resolver does not currently take into account...
opencv-python requires numpy>2.3.0, but you have numpy 2.1
```

**Решение:**
```bash
pip uninstall -y numpy opencv-python pillow moviepy
pip install "numpy>=1.20.0,<2.0.0"
pip install openai-whisper yt-dlp
```

Или используйте автоматический скрипт:
```bash
# Windows
fix_dependencies.bat

# Linux/Mac
./fix_dependencies.sh
```

---

### Проблема 2: FFmpeg не найден

**Симптомы:**
```
FileNotFoundError: [Errno 2] No such file or directory: 'ffmpeg'
```

**Решение:**
1. Установите FFmpeg (см. выше)
2. Убедитесь, что FFmpeg в PATH
3. Перезапустите терминал

**Проверка:**
```bash
ffmpeg -version
which ffmpeg  # Linux/Mac
where ffmpeg  # Windows
```

---

### Проблема 3: Медленная установка PyTorch

**Симптомы:** Установка зависает на torch

**Решение:**
```bash
# Сначала установите torch отдельно
pip install torch --index-url https://download.pytorch.org/whl/cpu

# Затем остальные зависимости
pip install openai-whisper yt-dlp "numpy>=1.20.0,<2.0.0"
```

---

## 📚 Дополнительная информация

### Документация внешних библиотек

- **OpenAI Whisper:** https://github.com/openai/whisper
- **yt-dlp:** https://github.com/yt-dlp/yt-dlp
- **NumPy:** https://numpy.org/doc/

### Поддерживаемые платформы

- ✅ Windows 10/11
- ✅ Linux (Ubuntu, Debian, Fedora, Arch)
- ✅ macOS 10.15+
- ✅ WSL (Windows Subsystem for Linux)

### Требования к оперативной памяти

| Модель Whisper | Минимум RAM | Рекомендуется RAM |
|----------------|-------------|-------------------|
| tiny, base | 2 GB | 4 GB |
| small | 4 GB | 8 GB |
| medium | 8 GB | 16 GB |
| large | 16 GB | 32 GB |

---

## 🆘 Помощь

Если возникли проблемы с зависимостями:

1. Прочитайте [FIX_DEPENDENCIES.md](FIX_DEPENDENCIES.md)
2. Проверьте версию Python: `python --version`
3. Проверьте установку FFmpeg: `ffmpeg -version`
4. Создайте новое виртуальное окружение:
   ```bash
   python -m venv venv
   source venv/bin/activate  # Linux/Mac
   venv\Scripts\activate     # Windows
   pip install -r requirements.txt
   ```

---

**Версия документа:** 1.0
**Последнее обновление:** 2025-01-XX
