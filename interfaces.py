"""
Интерфейсы (абстрактные базовые классы) для проекта
Использует паттерн Strategy и определяет контракты для компонентов
"""

from abc import ABC, abstractmethod                     # Импортируем ABC для создания интерфейсов
from typing import Tuple, Optional                      # Типы для аннотаций: кортеж и опциональное значение
from models import VideoInfo, TranscriptionResult, ProcessingConfig  # Импортируем модели данных


class IDownloader(ABC):
    """
    Интерфейс для загрузчиков видео (Strategy pattern)
    Позволяет легко добавлять новые источники видео (не только YouTube)
    """

    @abstractmethod
    def download(self, url: str, output_folder: str,
                 keep_video: bool, keep_audio: bool) -> Tuple[str, Optional[str], VideoInfo]:
        """
        Скачивает видео и аудио из источника

        Args:
            url: URL видео
            output_folder: Папка для сохранения
            keep_video: Сохранять ли видео
            keep_audio: Сохранять ли аудио

        Returns:
            Кортеж (путь к аудио для обработки, путь к видео, информация о видео)
        """
        pass


class ITranscriber(ABC):
    """
    Интерфейс для транскрибаторов (Strategy pattern)
    Позволяет использовать разные движки распознавания речи
    """

    @abstractmethod
    def transcribe(self, audio_file: str, language: Optional[str] = None) -> TranscriptionResult:
        """
        Транскрибирует аудио файл в текст

        Args:
            audio_file: Путь к аудио файлу
            language: Язык (None = автоопределение)

        Returns:
            Результат транскрибации
        """
        pass


class IFileManager(ABC):
    """
    Интерфейс для менеджера файлов (Strategy pattern)
    Отвечает за сохранение и организацию файлов
    """

    @abstractmethod
    def create_output_folder(self, base_folder: str, video_title: str) -> str:
        """
        Создает папку для результатов

        Args:
            base_folder: Базовая папка (например, "output")
            video_title: Название видео

        Returns:
            Путь к созданной папке
        """
        pass

    @abstractmethod
    def save_transcription(self, result: TranscriptionResult,
                          output_file: str, include_timestamps: bool) -> None:
        """
        Сохраняет транскрипцию в файл

        Args:
            result: Результат транскрибации
            output_file: Полный путь к файлу
            include_timestamps: Включать ли временные метки
        """
        pass

    @abstractmethod
    def move_files(self, source_folder: str, dest_folder: str,
                  video_file: Optional[str], audio_file: Optional[str],
                  keep_video: bool, keep_audio: bool) -> Tuple[Optional[str], Optional[str]]:
        """
        Перемещает файлы из временной папки в целевую

        Args:
            source_folder: Исходная папка
            dest_folder: Целевая папка
            video_file: Путь к видео файлу
            audio_file: Путь к аудио файлу
            keep_video: Сохранять ли видео
            keep_audio: Сохранять ли аудио

        Returns:
            Кортеж (новый путь к видео, новый путь к аудио)
        """
        pass


class IProgressObserver(ABC):
    """
    Интерфейс для наблюдателей прогресса (Observer pattern)
    Позволяет отслеживать прогресс обработки
    """

    @abstractmethod
    def on_start(self, total_videos: int) -> None:
        """Вызывается при начале обработки"""
        pass

    @abstractmethod
    def on_video_start(self, index: int, total: int, url: str) -> None:
        """Вызывается при начале обработки видео"""
        pass

    @abstractmethod
    def on_download_start(self, url: str) -> None:
        """Вызывается при начале скачивания"""
        pass

    @abstractmethod
    def on_download_complete(self, video_info: VideoInfo) -> None:
        """Вызывается при завершении скачивания"""
        pass

    @abstractmethod
    def on_transcription_start(self, model_size: str) -> None:
        """Вызывается при начале транскрибации"""
        pass

    @abstractmethod
    def on_transcription_complete(self, result: TranscriptionResult) -> None:
        """Вызывается при завершении транскрибации"""
        pass

    @abstractmethod
    def on_video_complete(self, index: int, total: int) -> None:
        """Вызывается при завершении обработки видео"""
        pass

    @abstractmethod
    def on_complete(self, total_videos: int) -> None:
        """Вызывается при завершении всей обработки"""
        pass

    @abstractmethod
    def on_error(self, error: Exception, context: str) -> None:
        """Вызывается при возникновении ошибки"""
        pass