# Диаграмма классов

## Общая структура (упрощенная UML)

```
┌─────────────────────────────────────────────────────────────┐
│                         main.py                              │
│  - Точка входа приложения                                   │
│  - Создает все компоненты (Dependency Injection)            │
│  - Запускает VideoProcessor                                  │
└──────────────────┬──────────────────────────────────────────┘
                   │
                   ▼
┌─────────────────────────────────────────────────────────────┐
│              VideoProcessor (Facade)                         │
│ ┌─────────────────────────────────────────────────────────┐ │
│ │ - _downloader: IDownloader                              │ │
│ │ - _transcriber: ITranscriber                            │ │
│ │ - _file_manager: IFileManager                           │ │
│ │ - _config: ProcessingConfig                             │ │
│ │ - _observers: List[IProgressObserver]                   │ │
│ ├─────────────────────────────────────────────────────────┤ │
│ │ + process_videos(urls): List[ProcessingResult]          │ │
│ │ + attach_observer(observer): void                       │ │
│ │ - _process_single_video(): ProcessingResult             │ │
│ │ - _notify_*(): void                                     │ │
│ └─────────────────────────────────────────────────────────┘ │
└──┬──────────┬──────────┬──────────┬──────────┬─────────────┘
   │          │          │          │          │
   │          │          │          │          │
   ▼          ▼          ▼          ▼          ▼
┌──────┐  ┌──────┐  ┌──────┐  ┌──────┐  ┌──────────────┐
│IDown │  │ITran │  │IFile │  │IConf │  │IProgress     │
│loader│  │scrib │  │Manag │  │ig    │  │Observer      │
│      │  │er    │  │er    │  │      │  │              │
└──┬───┘  └──┬───┘  └──┬───┘  └──┬───┘  └──┬───────────┘
   │         │         │         │         │
   │         │         │         │         │
   ▼         ▼         ▼         ▼         ▼
┌──────┐  ┌──────┐  ┌──────┐  ┌──────┐  ┌──────┐ ┌──────┐
│YouTube│ │Whisper│ │Local │  │Proc  │  │Console│ │Stati │
│Down   │ │Trans  │ │File  │  │essing│  │Progr  │ │stics │
│loader │ │criber │ │Manager│ │Config│  │Observer│ │Obs   │
└───────┘ └───────┘ └───────┘ └──────┘  └───────┘ └──────┘
```

## Детальная структура компонентов

### 1. Интерфейсы (interfaces.py)

```
<<interface>> IDownloader
├─ + download(url, output_folder, keep_video, keep_audio): Tuple

<<interface>> ITranscriber
├─ + transcribe(audio_file, language): TranscriptionResult

<<interface>> IFileManager
├─ + create_output_folder(base_folder, video_title): str
├─ + save_transcription(result, output_file, timestamps): void
└─ + move_files(source, dest, video, audio, keep_v, keep_a): Tuple

<<interface>> IProgressObserver
├─ + on_start(total_videos): void
├─ + on_video_start(index, total, url): void
├─ + on_download_start(url): void
├─ + on_download_complete(video_info): void
├─ + on_transcription_start(model_size): void
├─ + on_transcription_complete(result): void
├─ + on_video_complete(index, total): void
├─ + on_complete(total_videos): void
└─ + on_error(error, context): void
```

### 2. Модели данных (models.py)

```
@dataclass VideoInfo
├─ url: str
├─ title: str
├─ duration: Optional[float]
├─ language: Optional[str]
└─ + sanitize_title(): str

@dataclass TranscriptionResult
├─ text: str
├─ segments: List[Dict]
├─ language: str
├─ duration: float
├─ + get_word_count(): int
└─ + get_segment_count(): int

@dataclass ProcessingResult
├─ video_info: VideoInfo
├─ transcription: TranscriptionResult
├─ output_folder: str
├─ video_file: Optional[str]
├─ audio_file: Optional[str]
├─ transcript_file: Optional[str]
└─ + __str__(): str

@dataclass ProcessingConfig
├─ model_size: str
├─ language: Optional[str]
├─ output_folder: str
├─ output_file: str
├─ include_timestamps: bool
├─ keep_video: bool
├─ keep_audio: bool
└─ + validate(): bool
```

### 3. Реализации (Strategy pattern)

```
YouTubeDownloader implements IDownloader
├─ - _common_opts: dict
├─ + download(...): Tuple
├─ - _download_video(...): Tuple
└─ - _download_audio(...): Tuple

WhisperTranscriber implements ITranscriber
├─ - _model_size: str
├─ - _model: Optional[Model]  # Lazy Loading
├─ + transcribe(...): TranscriptionResult
├─ - _load_model(): void
├─ - _prepare_options(language): dict
└─ - _create_result(result): TranscriptionResult

LocalFileManager implements IFileManager
├─ + create_output_folder(...): str
├─ + save_transcription(...): void
├─ + move_files(...): Tuple
└─ - _sanitize_folder_name(filename): str
```

### 4. Наблюдатели (Observer pattern)

```
ConsoleProgressObserver implements IProgressObserver
├─ + on_start(total): void
├─ + on_video_start(index, total, url): void
├─ + on_download_complete(video_info): void
├─ + on_transcription_complete(result): void
├─ + on_complete(total): void
└─ + on_error(error, context): void

StatisticsObserver implements IProgressObserver
├─ - total_videos: int
├─ - processed_videos: int
├─ - failed_videos: int
├─ - total_duration: float
├─ - total_words: int
├─ + on_transcription_complete(result): void  # Собирает статистику
├─ + on_video_complete(index, total): void
├─ + on_complete(total): void  # Выводит статистику
└─ + on_error(error, context): void
```

## Диаграмма последовательности

```
User -> main.py: запустить
main.py -> config.py: загрузить настройки
main.py -> VideoProcessor: создать(downloader, transcriber, file_manager)
main.py -> VideoProcessor: attach_observer(ConsoleObserver)
main.py -> VideoProcessor: attach_observer(StatisticsObserver)
main.py -> VideoProcessor: process_videos(urls)

VideoProcessor -> Observers: on_start(total)

loop для каждого URL
    VideoProcessor -> Observers: on_video_start(index, total, url)
    VideoProcessor -> IDownloader: download(url, ...)
    IDownloader -> VideoProcessor: (audio, video, info)
    VideoProcessor -> Observers: on_download_complete(info)

    VideoProcessor -> IFileManager: create_output_folder(...)
    IFileManager -> VideoProcessor: folder_path

    VideoProcessor -> ITranscriber: transcribe(audio, language)
    ITranscriber -> VideoProcessor: TranscriptionResult
    VideoProcessor -> Observers: on_transcription_complete(result)

    VideoProcessor -> IFileManager: save_transcription(...)
    VideoProcessor -> IFileManager: move_files(...)

    VideoProcessor -> Observers: on_video_complete(index, total)
end

VideoProcessor -> Observers: on_complete(total)
VideoProcessor -> main.py: List[ProcessingResult]
main.py -> User: готово
```

## Паттерны в действии

### Strategy Pattern
```python
# Легко заменить реализацию
downloader = YouTubeDownloader()  # или VimeoDownloader()
transcriber = WhisperTranscriber()  # или GoogleSpeechTranscriber()
file_manager = LocalFileManager()  # или S3FileManager()
```

### Observer Pattern
```python
# Легко добавить новых наблюдателей
processor.attach_observer(ConsoleProgressObserver())
processor.attach_observer(StatisticsObserver())
processor.attach_observer(GUIProgressObserver())  # гипотетический
```

### Facade Pattern
```python
# Простой интерфейс к сложной системе
processor = VideoProcessor(...)
results = processor.process_videos(urls)  # Вся сложность скрыта
```

### Dependency Injection
```python
# Компоненты не создают свои зависимости
processor = VideoProcessor(
    downloader=downloader,      # Внедряем извне
    transcriber=transcriber,    # Внедряем извне
    file_manager=file_manager,  # Внедряем извне
    config=config               # Внедряем извне
)
```

## Расширяемость

### Добавить новый загрузчик
```python
class VimeoDownloader(IDownloader):
    def download(self, url, ...):
        # Реализация для Vimeo
        pass
```

### Добавить новый наблюдатель
```python
class TelegramNotificationObserver(IProgressObserver):
    def on_complete(self, total):
        # Отправить уведомление в Telegram
        pass
```

### Добавить хранилище в облаке
```python
class S3FileManager(IFileManager):
    def save_transcription(self, result, ...):
        # Сохранить в AWS S3
        pass
```