# Руководство по использованию ООП версии

## Быстрый старт

### 1. Настройка config.py

Все то же самое - настройте файл [config.py](config.py:1):

```python
VIDEO_URLS = [
    "https://youtu.be/kW4KKt_AFk4",
    "https://youtu.be/другое_видео",
]

MODEL_SIZE = "base"
LANGUAGE = None
# ... остальные настройки
```

### 2. Запуск

**Новый способ (ООП):**
```bash
python main.py
```

**Старый способ (все еще работает):**
```bash
python youtube_to_text_whisper.py
```

Оба способа используют одинаковый `config.py` и дают одинаковый результат!

## Что изменилось?

### Было (процедурный стиль)
```python
# youtube_to_text_whisper.py
def download_video(url):
    # 100 строк кода
    pass

def transcribe(audio):
    # 80 строк кода
    pass

def main():
    for url in urls:
        audio = download_video(url)
        result = transcribe(audio)
        save(result)
```

### Стало (ООП стиль)
```python
# main.py
downloader = YouTubeDownloader()    # Создаем объекты
transcriber = WhisperTranscriber()
file_manager = LocalFileManager()

processor = VideoProcessor(         # Фасад упрощает использование
    downloader, transcriber, file_manager, config
)

processor.attach_observer(ConsoleProgressObserver())  # Подписываемся на события
processor.attach_observer(StatisticsObserver())

results = processor.process_videos(urls)  # Обрабатываем все видео
```

## Преимущества новой версии

### 1. **Модульность**
Каждый компонент в отдельном файле:
- [models.py](models.py:1) - модели данных
- [downloaders.py](downloaders.py:1) - загрузчики
- [transcribers.py](transcribers.py:1) - транскрибаторы
- [file_manager.py](file_manager.py:1) - управление файлами
- [observers.py](observers.py:1) - наблюдатели
- [processor.py](processor.py:1) - главный процессор

### 2. **Легко расширять**

**Добавить загрузку с Vimeo:**
```python
# В downloaders.py
class VimeoDownloader(IDownloader):
    def download(self, url, ...):
        # Ваша реализация
        pass

# В main.py
downloader = VimeoDownloader()  # Просто меняем одну строку!
processor = VideoProcessor(downloader, ...)
```

**Добавить GUI прогресс-бар:**
```python
# В observers.py
class GUIProgressObserver(IProgressObserver):
    def on_video_start(self, index, total, url):
        self.progress_bar.update(index, total)
    # ...

# В main.py
processor.attach_observer(GUIProgressObserver())  # Добавляем наблюдателя
```

### 3. **Легко тестировать**

Можно создать mock-объекты для тестирования:

```python
# test_processor.py
class MockDownloader(IDownloader):
    def download(self, url, ...):
        # Возвращаем тестовые данные без реального скачивания
        return "test_audio.mp3", None, VideoInfo(url, "Test Video")

def test_processor():
    downloader = MockDownloader()  # Используем mock вместо реального
    transcriber = MockTranscriber()
    processor = VideoProcessor(downloader, transcriber, ...)
    results = processor.process_videos(["test_url"])
    assert len(results) == 1
```

### 4. **Типизация**

Все данные типизированы с помощью `@dataclass`:

```python
@dataclass
class VideoInfo:
    url: str              # IDE подсказывает тип
    title: str            # Проверка типов на этапе разработки
    duration: Optional[float]  # Явно указано, что может быть None
```

### 5. **Разделение ответственности**

Каждый класс делает только одно дело (SOLID принципы):

- `YouTubeDownloader` - **только** загружает с YouTube
- `WhisperTranscriber` - **только** транскрибирует
- `LocalFileManager` - **только** управляет файлами
- `VideoProcessor` - **только** координирует процесс

## Структура файлов

```
📁 transcribition_script_youtube/
├── 📄 main.py                    # ⭐ Новая точка входа (ООП)
├── 📄 youtube_to_text_whisper.py # Старая версия (совместимость)
├── 📄 config.py                  # Настройки (общий для обеих версий)
│
├── 📂 ООП компоненты:
│   ├── 📄 models.py              # Модели данных (DTO)
│   ├── 📄 interfaces.py          # Интерфейсы (абстракции)
│   ├── 📄 downloaders.py         # Загрузчики (Strategy)
│   ├── 📄 transcribers.py        # Транскрибаторы (Strategy)
│   ├── 📄 file_manager.py        # Менеджер файлов (Strategy)
│   ├── 📄 observers.py           # Наблюдатели (Observer)
│   └── 📄 processor.py           # Процессор (Facade)
│
├── 📂 Документация:
│   ├── 📄 README.md              # Руководство пользователя
│   ├── 📄 ARCHITECTURE.md        # Описание архитектуры
│   ├── 📄 CLASS_DIAGRAM.md       # Диаграммы классов
│   └── 📄 OOP_GUIDE.md           # Это руководство
│
└── 📂 output/                    # Результаты обработки
    ├── 📁 Название_Видео_1/
    └── 📁 Название_Видео_2/
```

## Примеры использования

### Простой запуск (как раньше)

```bash
# Настройте config.py
python main.py
```

### Программное использование

```python
from models import ProcessingConfig
from downloaders import YouTubeDownloader
from transcribers import WhisperTranscriber
from file_manager import LocalFileManager
from processor import VideoProcessor

# Создаём конфигурацию
config = ProcessingConfig(
    model_size="base",
    language="ru",
    keep_video=True,
    keep_audio=True
)

# Создаём компоненты
downloader = YouTubeDownloader()
transcriber = WhisperTranscriber(config.model_size)
file_manager = LocalFileManager()

# Создаём процессор
processor = VideoProcessor(
    downloader, transcriber, file_manager, config
)

# Обрабатываем видео
results = processor.process_videos([
    "https://youtu.be/video1",
    "https://youtu.be/video2"
])

# Работаем с результатами
for result in results:
    print(f"Видео: {result.video_info.title}")
    print(f"Слов: {result.transcription.get_word_count()}")
    print(f"Папка: {result.output_folder}")
```

### Использование с кастомными компонентами

```python
# Создаём свой наблюдатель
class MyCustomObserver(IProgressObserver):
    def on_complete(self, total):
        send_email(f"Обработано {total} видео")
    # ... другие методы

# Используем
processor.attach_observer(MyCustomObserver())
processor.process_videos(urls)
```

## Миграция с старой версии

1. **Ничего не делать** - старый скрипт `youtube_to_text_whisper.py` продолжает работать

2. **Постепенный переход** - используйте `main.py` для новых проектов

3. **Полный переход** - удалите старый скрипт, используйте только `main.py`

## Вопросы и ответы

**Q: Зачем две версии скрипта?**
A: Для обратной совместимости. Старые пользователи могут продолжать использовать `youtube_to_text_whisper.py`

**Q: Какую версию использовать?**
A: Для простых задач - любую. Для расширения функциональности - новую ООП версию (`main.py`)

**Q: Будет ли поддерживаться старая версия?**
A: Да, но новые функции будут добавляться только в ООП версию

**Q: Что если мне нужна только загрузка без транскрибации?**
A: В ООП версии легко:
```python
downloader = YouTubeDownloader()
audio, video, info = downloader.download(url, folder, True, True)
```

**Q: Как добавить поддержку других языков?**
A: Измените валидацию в `ProcessingConfig.validate()` и добавьте в `WhisperTranscriber`

## Полезные ссылки

- [ARCHITECTURE.md](ARCHITECTURE.md) - Подробное описание архитектуры
- [CLASS_DIAGRAM.md](CLASS_DIAGRAM.md) - Диаграммы классов
- [README.md](README.md) - Основная документация

## Для разработчиков

Если вы хотите расширить функциональность:

1. Изучите [ARCHITECTURE.md](ARCHITECTURE.md) - паттерны и принципы
2. Посмотрите [CLASS_DIAGRAM.md](CLASS_DIAGRAM.md) - структура классов
3. Создайте свои реализации интерфейсов из [interfaces.py](interfaces.py:1)
4. Используйте их через Dependency Injection в [main.py](main.py:1)

**Пример:**
```python
# 1. Создайте класс
class MyDownloader(IDownloader):
    def download(self, ...): pass

# 2. Используйте
downloader = MyDownloader()
processor = VideoProcessor(downloader, ...)
```

Готово! 🎉