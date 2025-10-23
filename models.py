"""
Модели данных для проекта YouTube to Text Converter
Использует dataclass для удобного создания классов данных
"""

from dataclasses import dataclass
from typing import Optional, List, Dict


@dataclass
class VideoInfo:
    """Информация о видео (Data Transfer Object pattern)"""
    url: str                                    # URL видео на YouTube
    title: str                                  # Название видео
    duration: Optional[float] = None           # Длительность в секундах
    language: Optional[str] = None             # Язык видео

    def sanitize_title(self) -> str:
        """Очищает название от недопустимых символов для имени папки"""
        import re
        # Заменяем недопустимые символы на подчеркивание
        clean_title = re.sub(r'[<>:"/\\|?*]', '_', self.title)
        # Удаляем точки в конце
        clean_title = clean_title.rstrip('.')
        # Ограничиваем длину
        clean_title = clean_title[:200]
        return clean_title.strip()


@dataclass
class TranscriptionResult:
    """Результат транскрибации (Data Transfer Object pattern)"""
    text: str                                   # Полный текст транскрипции
    segments: List[Dict]                        # Список сегментов с временными метками
    language: str                               # Определенный язык
    duration: float                             # Длительность аудио

    def get_word_count(self) -> int:
        """Возвращает количество слов в транскрипции"""
        return len(self.text.split())

    def get_segment_count(self) -> int:
        """Возвращает количество сегментов"""
        return len(self.segments)


@dataclass
class ProcessingResult:
    """Результат обработки видео (Data Transfer Object pattern)"""
    video_info: VideoInfo                       # Информация о видео
    transcription: TranscriptionResult         # Результат транскрибации
    output_folder: str                          # Папка с результатами
    video_file: Optional[str] = None           # Путь к видео файлу
    audio_file: Optional[str] = None           # Путь к аудио файлу
    transcript_file: Optional[str] = None      # Путь к файлу транскрипции

    def __str__(self) -> str:
        """Красивое строковое представление результата"""
        return f"""
Результаты обработки:
  Видео: {self.video_info.title}
  Папка: {self.output_folder}
  Транскрипция: {self.transcript_file}
  Слов: {self.transcription.get_word_count()}
  Сегментов: {self.transcription.get_segment_count()}
  Длительность: {self.transcription.duration:.2f} сек
"""


@dataclass
class ProcessingConfig:
    """Конфигурация обработки видео (Builder pattern можно применить)"""
    model_size: str = "base"                    # Размер модели Whisper
    language: Optional[str] = None              # Язык (None = автоопределение)
    output_folder: str = "output"               # Основная папка для результатов
    output_file: str = "transcript.txt"         # Имя файла транскрипции
    include_timestamps: bool = False            # Включать временные метки
    keep_video: bool = True                     # Сохранять видео файл
    keep_audio: bool = True                     # Сохранять аудио файл

    def validate(self) -> bool:
        """Проверяет корректность конфигурации"""
        valid_models = ["tiny", "base", "small", "medium", "large"]
        if self.model_size not in valid_models:
            raise ValueError(f"Неверный размер модели: {self.model_size}. "
                           f"Допустимые: {', '.join(valid_models)}")

        if self.language and self.language not in ["ru", "en", "auto"]:
            raise ValueError(f"Неверный язык: {self.language}. "
                           f"Допустимые: ru, en, auto или None")

        return True