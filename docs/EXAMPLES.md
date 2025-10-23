# Примеры расширения функциональности

Этот файл содержит готовые примеры, как можно расширить систему используя паттерны проектирования.

## Пример 1: Добавить поддержку Vimeo

```python
# downloaders.py - добавьте этот класс

class VimeoDownloader(IDownloader):
    """Загрузчик для Vimeo видео"""

    def download(self, url: str, output_folder: str,
                 keep_video: bool, keep_audio: bool) -> Tuple[str, Optional[str], VideoInfo]:
        """Загружает видео с Vimeo"""
        print(f"\nСкачивание из Vimeo: {url}")

        # Настройки для yt-dlp (он поддерживает Vimeo)
        common_opts = {
            'quiet': False,
        }

        video_file = None
        audio_file = None
        video_title = None

        # Скачиваем видео (если нужно)
        if keep_video:
            video_opts = {
                **common_opts,
                'format': 'best',
                'outtmpl': os.path.join(output_folder, 'video.%(ext)s'),
            }

            with yt_dlp.YoutubeDL(video_opts) as ydl:
                info = ydl.extract_info(url, download=True)
                video_title = info.get('title', 'video')
                ext = info.get('ext', 'mp4')
                video_file = os.path.join(output_folder, f"video.{ext}")

        # Скачиваем аудио
        audio_opts = {
            **common_opts,
            'format': 'bestaudio/best',
            'postprocessors': [{
                'key': 'FFmpegExtractAudio',
                'preferredcodec': 'mp3',
            }],
            'outtmpl': os.path.join(output_folder, 'audio_temp'),
        }

        with yt_dlp.YoutubeDL(audio_opts) as ydl:
            if not video_title:
                info = ydl.extract_info(url, download=True)
                video_title = info.get('title', 'video')
            else:
                ydl.download([url])

        audio_file = os.path.join(output_folder, "audio_temp.mp3")

        # Копируем аудио если нужно
        if keep_audio:
            import shutil
            audio_save = os.path.join(output_folder, "audio.mp3")
            shutil.copy(audio_file, audio_save)

        video_info = VideoInfo(url=url, title=video_title)
        return audio_file, video_file, video_info


# Использование в main.py:
downloader = VimeoDownloader()  # Вместо YouTubeDownloader()
processor = VideoProcessor(downloader, transcriber, file_manager, config)
```

## Пример 2: Уведомления в Telegram

```python
# observers.py - добавьте этот класс

import requests

class TelegramNotificationObserver(IProgressObserver):
    """Отправляет уведомления в Telegram"""

    def __init__(self, bot_token: str, chat_id: str):
        self.bot_token = bot_token
        self.chat_id = chat_id
        self.base_url = f"https://api.telegram.org/bot{bot_token}/sendMessage"

    def _send_message(self, text: str):
        """Отправляет сообщение в Telegram"""
        try:
            requests.post(self.base_url, json={
                'chat_id': self.chat_id,
                'text': text,
                'parse_mode': 'Markdown'
            })
        except Exception as e:
            print(f"Ошибка отправки в Telegram: {e}")

    def on_start(self, total_videos: int) -> None:
        self._send_message(f"🎬 Начата обработка {total_videos} видео")

    def on_video_start(self, index: int, total: int, url: str) -> None:
        self._send_message(f"📹 Обработка видео {index}/{total}\n{url}")

    def on_download_start(self, url: str) -> None:
        pass

    def on_download_complete(self, video_info: VideoInfo) -> None:
        self._send_message(f"✅ Скачано: {video_info.title}")

    def on_transcription_start(self, model_size: str) -> None:
        pass

    def on_transcription_complete(self, result: TranscriptionResult) -> None:
        words = result.get_word_count()
        duration = result.duration
        self._send_message(
            f"📝 Транскрибация завершена\n"
            f"Слов: {words}\n"
            f"Длительность: {duration:.1f} сек"
        )

    def on_video_complete(self, index: int, total: int) -> None:
        pass

    def on_complete(self, total_videos: int) -> None:
        self._send_message(f"🎉 Все {total_videos} видео обработаны!")

    def on_error(self, error: Exception, context: str) -> None:
        self._send_message(f"❌ Ошибка при {context}: {error}")


# Использование в main.py:
telegram_observer = TelegramNotificationObserver(
    bot_token="YOUR_BOT_TOKEN",
    chat_id="YOUR_CHAT_ID"
)
processor.attach_observer(telegram_observer)
```

## Пример 3: Сохранение в облако (AWS S3)

```python
# file_manager.py - добавьте этот класс

import boto3
from botocore.exceptions import ClientError

class S3FileManager(IFileManager):
    """Менеджер для работы с AWS S3"""

    def __init__(self, bucket_name: str, aws_access_key: str, aws_secret_key: str):
        self.bucket_name = bucket_name
        self.s3_client = boto3.client(
            's3',
            aws_access_key_id=aws_access_key,
            aws_secret_access_key=aws_secret_key
        )

    def create_output_folder(self, base_folder: str, video_title: str) -> str:
        """Создает "папку" в S3 (на самом деле это префикс)"""
        clean_title = self._sanitize_folder_name(video_title)
        s3_folder = f"{base_folder}/{clean_title}"
        return s3_folder

    def save_transcription(self, result: TranscriptionResult,
                          output_file: str, include_timestamps: bool) -> None:
        """Сохраняет транскрипцию в S3"""
        # Формируем текст
        if include_timestamps:
            text = "\n".join([
                f"[{s['start']:.2f} -> {s['end']:.2f}] {s['text']}"
                for s in result.segments
            ])
        else:
            text = result.text

        # Загружаем в S3
        try:
            self.s3_client.put_object(
                Bucket=self.bucket_name,
                Key=output_file,
                Body=text.encode('utf-8')
            )
            print(f"✓ Транскрипция загружена в S3: s3://{self.bucket_name}/{output_file}")
        except ClientError as e:
            print(f"❌ Ошибка загрузки в S3: {e}")
            raise

    def move_files(self, source_folder: str, dest_folder: str,
                  video_file: Optional[str], audio_file: Optional[str],
                  keep_video: bool, keep_audio: bool) -> Tuple[Optional[str], Optional[str]]:
        """Загружает файлы в S3"""
        new_video_path = None
        new_audio_path = None

        # Загружаем видео
        if video_file and keep_video and os.path.exists(video_file):
            s3_video_key = f"{dest_folder}/video.{video_file.split('.')[-1]}"
            self._upload_file(video_file, s3_video_key)
            new_video_path = f"s3://{self.bucket_name}/{s3_video_key}"
            os.remove(video_file)

        # Загружаем аудио
        if audio_file and keep_audio and os.path.exists(audio_file):
            s3_audio_key = f"{dest_folder}/audio.mp3"
            self._upload_file(audio_file, s3_audio_key)
            new_audio_path = f"s3://{self.bucket_name}/{s3_audio_key}"
            os.remove(audio_file)

        # Удаляем временную папку
        import shutil
        shutil.rmtree(source_folder)

        return new_video_path, new_audio_path

    def _upload_file(self, file_path: str, s3_key: str):
        """Загружает файл в S3"""
        try:
            self.s3_client.upload_file(file_path, self.bucket_name, s3_key)
            print(f"✓ Загружено в S3: s3://{self.bucket_name}/{s3_key}")
        except ClientError as e:
            print(f"❌ Ошибка загрузки {file_path}: {e}")
            raise

    @staticmethod
    def _sanitize_folder_name(filename: str) -> str:
        import re
        filename = re.sub(r'[<>:"/\\|?*]', '_', filename)
        filename = filename.rstrip('.')
        return filename[:200].strip()


# Использование в main.py:
file_manager = S3FileManager(
    bucket_name="my-youtube-transcripts",
    aws_access_key="YOUR_AWS_KEY",
    aws_secret_key="YOUR_AWS_SECRET"
)
processor = VideoProcessor(downloader, transcriber, file_manager, config)
```

## Пример 4: Логирование в файл

```python
# observers.py - добавьте этот класс

import logging
from datetime import datetime

class FileLoggingObserver(IProgressObserver):
    """Логирует все события в файл"""

    def __init__(self, log_file: str = "processing.log"):
        logging.basicConfig(
            filename=log_file,
            level=logging.INFO,
            format='%(asctime)s - %(levelname)s - %(message)s',
            encoding='utf-8'
        )
        self.logger = logging.getLogger(__name__)

    def on_start(self, total_videos: int) -> None:
        self.logger.info(f"Начата обработка {total_videos} видео")

    def on_video_start(self, index: int, total: int, url: str) -> None:
        self.logger.info(f"[{index}/{total}] Обработка: {url}")

    def on_download_start(self, url: str) -> None:
        self.logger.info(f"Скачивание: {url}")

    def on_download_complete(self, video_info: VideoInfo) -> None:
        self.logger.info(f"Скачано: {video_info.title}")

    def on_transcription_start(self, model_size: str) -> None:
        self.logger.info(f"Транскрибация с моделью {model_size}")

    def on_transcription_complete(self, result: TranscriptionResult) -> None:
        self.logger.info(
            f"Транскрибация завершена: {result.get_word_count()} слов, "
            f"{result.duration:.1f} сек, язык: {result.language}"
        )

    def on_video_complete(self, index: int, total: int) -> None:
        self.logger.info(f"[{index}/{total}] Видео обработано")

    def on_complete(self, total_videos: int) -> None:
        self.logger.info(f"Все {total_videos} видео обработаны успешно")

    def on_error(self, error: Exception, context: str) -> None:
        self.logger.error(f"Ошибка при {context}: {str(error)}", exc_info=True)


# Использование в main.py:
processor.attach_observer(FileLoggingObserver("youtube_processing.log"))
```

## Пример 5: Фильтрация видео по длительности

```python
# downloaders.py - модифицируйте YouTubeDownloader

class YouTubeDownloaderWithFilter(YouTubeDownloader):
    """Загрузчик с фильтрацией по длительности"""

    def __init__(self, max_duration: int = None, min_duration: int = None):
        super().__init__()
        self.max_duration = max_duration  # в секундах
        self.min_duration = min_duration  # в секундах

    def download(self, url: str, output_folder: str,
                 keep_video: bool, keep_audio: bool) -> Tuple[str, Optional[str], VideoInfo]:
        """Скачивает только если видео подходит по длительности"""

        # Сначала получаем информацию о видео
        with yt_dlp.YoutubeDL({'quiet': True}) as ydl:
            info = ydl.extract_info(url, download=False)
            duration = info.get('duration', 0)
            title = info.get('title', 'video')

        # Проверяем длительность
        if self.max_duration and duration > self.max_duration:
            raise ValueError(
                f"Видео слишком длинное ({duration}s > {self.max_duration}s): {title}"
            )

        if self.min_duration and duration < self.min_duration:
            raise ValueError(
                f"Видео слишком короткое ({duration}s < {self.min_duration}s): {title}"
            )

        # Если подходит - скачиваем
        return super().download(url, output_folder, keep_video, keep_audio)


# Использование в main.py:
downloader = YouTubeDownloaderWithFilter(
    max_duration=3600,  # не больше часа
    min_duration=60     # не меньше минуты
)
processor = VideoProcessor(downloader, transcriber, file_manager, config)
```

## Пример 6: Несколько транскрибаторов (Composite pattern)

```python
# transcribers.py - добавьте этот класс

class MultiTranscriber(ITranscriber):
    """Использует несколько транскрибаторов и выбирает лучший результат"""

    def __init__(self, transcribers: List[ITranscriber]):
        self.transcribers = transcribers

    def transcribe(self, audio_file: str, language: Optional[str] = None) -> TranscriptionResult:
        """Транскрибирует несколькими способами и выбирает лучший"""
        results = []

        for i, transcriber in enumerate(self.transcribers):
            print(f"\nТранскрибатор {i+1}/{len(self.transcribers)}...")
            try:
                result = transcriber.transcribe(audio_file, language)
                results.append(result)
            except Exception as e:
                print(f"Ошибка в транскрибаторе {i+1}: {e}")

        if not results:
            raise Exception("Все транскрибаторы вернули ошибку")

        # Выбираем результат с наибольшим количеством слов (самый полный)
        best_result = max(results, key=lambda r: r.get_word_count())
        print(f"\n✓ Выбран лучший результат: {best_result.get_word_count()} слов")

        return best_result


# Использование в main.py:
transcriber = MultiTranscriber([
    WhisperTranscriber("base"),
    WhisperTranscriber("small"),
])
processor = VideoProcessor(downloader, transcriber, file_manager, config)
```

## Комбинированный пример

```python
# main.py - полная настройка с расширениями

from downloaders import YouTubeDownloaderWithFilter
from transcribers import WhisperTranscriber
from file_manager import S3FileManager
from observers import (
    ConsoleProgressObserver,
    StatisticsObserver,
    TelegramNotificationObserver,
    FileLoggingObserver
)

# Создаём компоненты с расширенной функциональностью
downloader = YouTubeDownloaderWithFilter(max_duration=3600)
transcriber = WhisperTranscriber("base")
file_manager = S3FileManager("my-bucket", "aws-key", "aws-secret")

# Создаём процессор
processor = VideoProcessor(downloader, transcriber, file_manager, config)

# Подписываем всех наблюдателей
processor.attach_observer(ConsoleProgressObserver())
processor.attach_observer(StatisticsObserver())
processor.attach_observer(TelegramNotificationObserver("bot-token", "chat-id"))
processor.attach_observer(FileLoggingObserver("process.log"))

# Обрабатываем
results = processor.process_videos(config.VIDEO_URLS)
```

Вот и всё! Благодаря паттернам проектирования система легко расширяется без изменения существующего кода.