# Архитектура проекта YouTube to Text Converter

## Обзор

Проект переписан с использованием объектно-ориентированного программирования (ООП) и популярных паттернов проектирования для обеспечения гибкости, расширяемости и поддерживаемости кода.

## Применённые паттерны проектирования

### 1. **Strategy Pattern** (Стратегия)

Используется для взаимозаменяемых алгоритмов:

- **IDownloader** - интерфейс для загрузчиков видео
  - `YouTubeDownloader` - загрузка с YouTube
  - Легко добавить: `VimeoDownloader`, `LocalFileLoader`, и т.д.

- **ITranscriber** - интерфейс для транскрибаторов
  - `WhisperTranscriber` - транскрибация через OpenAI Whisper
  - Легко добавить: `GoogleSpeechTranscriber`, `AzureSpeechTranscriber`

- **IFileManager** - интерфейс для менеджеров файлов
  - `LocalFileManager` - работа с локальной ФС
  - Легко добавить: `CloudStorageManager`, `S3Manager`

**Преимущества:**
- Легко добавлять новые источники видео
- Легко заменять движок транскрибации
- Легко изменять способ хранения файлов

```python
# Пример использования Strategy
downloader = YouTubeDownloader()  # или VimeoDownloader()
transcriber = WhisperTranscriber()  # или GoogleSpeechTranscriber()
```

### 2. **Observer Pattern** (Наблюдатель)

Используется для отслеживания прогресса обработки:

- **IProgressObserver** - интерфейс наблюдателя
  - `ConsoleProgressObserver` - вывод в консоль
  - `StatisticsObserver` - сбор статистики
  - Легко добавить: `GUIProgressObserver`, `WebSocketObserver`

**Преимущества:**
- Разделение логики обработки и отображения прогресса
- Можно подписать несколько наблюдателей одновременно
- Легко добавлять новые способы отображения прогресса

```python
# Подписываем нескольких наблюдателей
processor.attach_observer(ConsoleProgressObserver())
processor.attach_observer(StatisticsObserver())
processor.attach_observer(GUIProgressObserver())  # гипотетический
```

### 3. **Facade Pattern** (Фасад)

Класс `VideoProcessor` предоставляет простой интерфейс к сложной подсистеме:

**Преимущества:**
- Скрывает сложность взаимодействия компонентов
- Предоставляет единую точку входа
- Упрощает использование системы

```python
# Простое использование через Facade
processor = VideoProcessor(downloader, transcriber, file_manager, config)
results = processor.process_videos(urls)  # Вся сложность скрыта
```

### 4. **Data Transfer Object (DTO)**

Классы для передачи данных между слоями:

- `VideoInfo` - информация о видео
- `TranscriptionResult` - результат транскрибации
- `ProcessingResult` - результат обработки
- `ProcessingConfig` - конфигурация

**Преимущества:**
- Типизированные данные (используется @dataclass)
- Валидация данных
- Инкапсуляция бизнес-логики (методы в DTO)

```python
@dataclass
class VideoInfo:
    url: str
    title: str

    def sanitize_title(self) -> str:
        # Бизнес-логика в DTO
        ...
```

### 5. **Template Method** (Шаблонный метод)

Метод `_process_single_video` в `VideoProcessor` определяет скелет алгоритма:

```python
def _process_single_video(self, url: str, index: int, total: int):
    # 1. Скачивание
    audio_file, video_file, video_info = self._download_video(url)

    # 2. Создание папки
    output_folder = self._file_manager.create_output_folder(...)

    # 3. Транскрибация
    transcription = self._transcribe_audio(audio_file)

    # 4. Сохранение
    transcript_file = self._save_transcription(...)

    # 5. Перемещение файлов
    final_video, final_audio = self._move_files(...)

    # 6. Вывод статистики
    self._print_statistics(...)
```

### 6. **Dependency Injection** (Внедрение зависимостей)

Компоненты не создают свои зависимости, а получают их извне:

```python
# Создаём зависимости
downloader = YouTubeDownloader()
transcriber = WhisperTranscriber()
file_manager = LocalFileManager()

# Внедряем через конструктор
processor = VideoProcessor(
    downloader=downloader,
    transcriber=transcriber,
    file_manager=file_manager,
    config=config
)
```

**Преимущества:**
- Легко тестировать (можно подставить mock-объекты)
- Слабая связанность между компонентами
- Гибкая конфигурация

### 7. **Lazy Loading** (Ленивая загрузка)

Модель Whisper загружается только при первом использовании:

```python
class WhisperTranscriber:
    def __init__(self, model_size: str = "base"):
        self._model = None  # Не загружаем сразу

    def transcribe(self, audio_file: str, ...):
        if self._model is None:
            self._load_model()  # Загружаем при первом использовании
```

## Структура проекта

```
transcribition_script_youtube/
├── main.py                    # Точка входа (использует Facade)
├── config.py                  # Конфигурация пользователя
│
├── models.py                  # DTO классы (данные)
├── interfaces.py              # Абстрактные интерфейсы
│
├── downloaders.py             # Реализации IDownloader (Strategy)
├── transcribers.py            # Реализации ITranscriber (Strategy)
├── file_manager.py            # Реализации IFileManager (Strategy)
├── observers.py               # Реализации IProgressObserver (Observer)
│
├── processor.py               # VideoProcessor (Facade + Template Method)
│
├── youtube_to_text_whisper.py # Старая версия (для совместимости)
├── README.md                  # Документация пользователя
└── ARCHITECTURE.md            # Документация архитектуры (этот файл)
```

## Принципы SOLID

### 1. **Single Responsibility Principle** (Принцип единственной ответственности)
Каждый класс отвечает за одну задачу:
- `YouTubeDownloader` - только загрузка
- `WhisperTranscriber` - только транскрибация
- `LocalFileManager` - только управление файлами

### 2. **Open/Closed Principle** (Принцип открытости/закрытости)
Система открыта для расширения, но закрыта для модификации:
- Можно добавить новый `VimeoDownloader` без изменения существующего кода
- Можно добавить новый `GUIProgressObserver` без изменения `VideoProcessor`

### 3. **Liskov Substitution Principle** (Принцип подстановки Барбары Лисков)
Объекты можно заменять их наследниками без изменения работы программы:
```python
# Можно заменить любую реализацию IDownloader
downloader: IDownloader = YouTubeDownloader()
downloader: IDownloader = VimeoDownloader()  # Работает одинаково
```

### 4. **Interface Segregation Principle** (Принцип разделения интерфейса)
Интерфейсы не содержат лишних методов:
- `IDownloader` - только методы для загрузки
- `ITranscriber` - только методы для транскрибации
- `IFileManager` - только методы для работы с файлами

### 5. **Dependency Inversion Principle** (Принцип инверсии зависимостей)
Зависимости направлены на абстракции, а не на конкретные классы:
```python
class VideoProcessor:
    def __init__(self,
                 downloader: IDownloader,      # Абстракция
                 transcriber: ITranscriber,    # Абстракция
                 file_manager: IFileManager):  # Абстракция
        ...
```

## Как расширить систему

### Добавить новый источник видео

1. Создать класс, реализующий `IDownloader`:
```python
class VimeoDownloader(IDownloader):
    def download(self, url: str, ...) -> Tuple[str, Optional[str], VideoInfo]:
        # Реализация загрузки с Vimeo
        ...
```

2. Использовать в main.py:
```python
downloader = VimeoDownloader()  # Вместо YouTubeDownloader
processor = VideoProcessor(downloader, ...)
```

### Добавить новый транскрибатор

1. Создать класс, реализующий `ITranscriber`:
```python
class GoogleSpeechTranscriber(ITranscriber):
    def transcribe(self, audio_file: str, ...) -> TranscriptionResult:
        # Используем Google Speech API
        ...
```

2. Использовать в main.py:
```python
transcriber = GoogleSpeechTranscriber()  # Вместо WhisperTranscriber
processor = VideoProcessor(..., transcriber, ...)
```

### Добавить GUI прогресс-бар

1. Создать класс, реализующий `IProgressObserver`:
```python
class GUIProgressObserver(IProgressObserver):
    def on_start(self, total_videos: int) -> None:
        # Инициализировать прогресс-бар
        ...

    def on_video_start(self, index: int, total: int, url: str) -> None:
        # Обновить прогресс-бар
        ...
```

2. Подписать на события:
```python
processor.attach_observer(GUIProgressObserver())
```

## Преимущества новой архитектуры

1. **Тестируемость** - легко писать unit-тесты с mock-объектами
2. **Расширяемость** - легко добавлять новые функции
3. **Поддерживаемость** - код организован и понятен
4. **Переиспользуемость** - компоненты можно использовать в других проектах
5. **Гибкость** - легко менять поведение без изменения кода

## Запуск

```bash
python main.py
```

Все настройки задаются в файле `config.py`