# Быстрый старт 🚀

## Какую версию использовать?

### 🎯 Простая версия (`youtube_to_text_whisper.py`)
**Используйте, если:**
- Вам нужно просто скачать и транскрибировать видео
- Не планируете расширять функциональность
- Хотите минимум кода и максимум простоты

**Запуск:**
```bash
python youtube_to_text_whisper.py
```

### 🏗️ Профессиональная версия (`main.py`)
**Используйте, если:**
- Планируете добавлять новые функции (Telegram уведомления, облако, и т.д.)
- Хотите изучить паттерны проектирования
- Нужна модульная и тестируемая архитектура
- Разрабатываете коммерческий продукт

**Запуск:**
```bash
python main.py
```

**Обе версии используют один и тот же `config.py`!**

---

## Шаг 1: Установка зависимостей

```bash
pip install yt-dlp openai-whisper
```

Убедитесь, что установлен FFmpeg:
- Windows: https://ffmpeg.org/download.html
- Linux: `sudo apt install ffmpeg`
- macOS: `brew install ffmpeg`

---

## Шаг 2: Настройка config.py

Создайте или отредактируйте файл `config.py`:

```python
# Список видео для обработки
VIDEO_URLS = [
    "https://youtu.be/kW4KKt_AFk4",
]

# Настройки Whisper
MODEL_SIZE = "base"  # tiny, base, small, medium, large
LANGUAGE = None      # None, "ru", "en"

# 🆕 НОВОЕ! Режим скачивания (выберите один):
DOWNLOAD_MODE = "full_video"  # full_video / video_no_audio / audio_only / transcription_only / all_files

# Дополнительные настройки
INCLUDE_TIMESTAMPS = False

# Папки и файлы
OUTPUT_FOLDER = "output"
OUTPUT_FILE = "transcript.txt"
```

### 🆕 Доступные режимы скачивания:

- `full_video` - Видео со звуком + транскрипция (рекомендуется)
- `video_no_audio` - Видео БЕЗ звука + транскрипция (экономия места)
- `audio_only` - Только аудио + транскрипция
- `transcription_only` - Только транскрипция (минимум места)
- `all_files` - Все файлы (видео + аудио + транскрипция)

📖 **Подробнее:** См. [DOWNLOAD_MODES_GUIDE.md](../DOWNLOAD_MODES_GUIDE.md)

---

## Шаг 3: Запуск

### Простая версия
```bash
python youtube_to_text_whisper.py
```

### Профессиональная версия
```bash
python main.py
```

---

## Результат

После выполнения вы получите (зависит от выбранного `DOWNLOAD_MODE`):

### Режим `full_video` (по умолчанию):
```
output/
└── Название_Видео/
    ├── transcript.txt  # Текст транскрипции
    └── video.mp4       # Видео со звуком
```

### Режим `all_files`:
```
output/
└── Название_Видео/
    ├── transcript.txt  # Текст транскрипции
    ├── video.mp4       # Видео со звуком
    └── audio.mp3       # Аудио дорожка
```

📖 **Подробнее о всех режимах:** См. [DOWNLOAD_MODES_GUIDE.md](../DOWNLOAD_MODES_GUIDE.md)

---

## Что дальше?

### Если используете простую версию:
- Просто запускайте скрипт с разными настройками в `config.py`
- Готово! ✅

### Если используете ООП версию:
Изучите документацию для расширения:
- [ARCHITECTURE.md](ARCHITECTURE.md) - Архитектура и паттерны
- [OOP_GUIDE.md](OOP_GUIDE.md) - Руководство по ООП версии
- [EXAMPLES.md](EXAMPLES.md) - Примеры расширений
- [CLASS_DIAGRAM.md](CLASS_DIAGRAM.md) - Диаграммы классов

---

## Частые вопросы

**Q: Можно ли использовать обе версии?**
A: Да! Они независимы и используют один `config.py`

**Q: Какая версия быстрее?**
A: Одинаковая скорость - обе используют один и тот же код скачивания и транскрибации

**Q: Могу ли я переключиться между версиями?**
A: Да, в любой момент. Просто запускайте нужный файл

**Q: Где результаты?**
A: В папке `output/`, каждое видео в отдельной папке

**Q: Как обработать несколько видео?**
A: Добавьте URL в список `VIDEO_URLS` в `config.py`

---

## Нужна помощь?

- [README.md](README.md) - Полная документация
- [OOP_GUIDE.md](OOP_GUIDE.md) - Гайд по ООП версии
- [EXAMPLES.md](EXAMPLES.md) - Примеры расширений

---

## Структура проекта

```
📁 Проект
├── 📄 config.py                  # ⚙️ НАСТРОЙКИ (начните здесь!)
│
├── 🎯 Запускаемые файлы:
│   ├── 📄 youtube_to_text_whisper.py  # Простая версия
│   └── 📄 main.py                     # Профессиональная версия
│
├── 📂 ООП компоненты (для main.py):
│   ├── models.py
│   ├── interfaces.py
│   ├── downloaders.py
│   ├── transcribers.py
│   ├── file_manager.py
│   ├── observers.py
│   └── processor.py
│
├── 📂 Документация:
│   ├── README.md           # Основная документация
│   ├── QUICK_START.md      # Этот файл
│   ├── ARCHITECTURE.md     # Архитектура (ООП)
│   ├── OOP_GUIDE.md        # Гайд по ООП
│   └── EXAMPLES.md         # Примеры расширений
│
└── 📂 output/              # Результаты
    └── ...
```

---

**Готово! Запустите `python youtube_to_text_whisper.py` или `python main.py` и начните работу! 🎉**