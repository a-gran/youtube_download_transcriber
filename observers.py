"""
Наблюдатели для отслеживания прогресса обработки (Observer pattern)
"""

from interfaces import IProgressObserver
from models import VideoInfo, TranscriptionResult


class ConsoleProgressObserver(IProgressObserver):
    """
    Наблюдатель, выводящий прогресс в консоль
    Реализует Observer pattern для отслеживания прогресса
    """

    def on_start(self, total_videos: int) -> None:
        """Вызывается при начале обработки"""
        print("=" * 70)
        print("YouTube to Text Converter (OpenAI Whisper)")
        print("=" * 70)
        print(f"\nКоличество видео для обработки: {total_videos}")

    def on_video_start(self, index: int, total: int, url: str) -> None:
        """Вызывается при начале обработки видео"""
        print(f"\n\n{'='*70}")
        print(f"ВИДЕО {index} из {total}")
        print(f"{'='*70}")
        print(f"\nОбработка видео: {url}")
        print("=" * 70)

    def on_download_start(self, url: str) -> None:
        """Вызывается при начале скачивания"""
        # Уже выводится в downloaders
        pass

    def on_download_complete(self, video_info: VideoInfo) -> None:
        """Вызывается при завершении скачивания"""
        print(f"\n✓ Название видео: {video_info.title}")

    def on_transcription_start(self, model_size: str) -> None:
        """Вызывается при начале транскрибации"""
        # Уже выводится в transcribers
        pass

    def on_transcription_complete(self, result: TranscriptionResult) -> None:
        """Вызывается при завершении транскрибации"""
        print(f"\n✓ Определенный язык: {result.language}")

    def on_video_complete(self, index: int, total: int) -> None:
        """Вызывается при завершении обработки видео"""
        pass

    def on_complete(self, total_videos: int) -> None:
        """Вызывается при завершении всей обработки"""
        print(f"\n\n{'='*70}")
        print("ВСЕ ВИДЕО ОБРАБОТАНЫ!")
        print(f"{'='*70}")

    def on_error(self, error: Exception, context: str) -> None:
        """Вызывается при возникновении ошибки"""
        print(f"\n❌ Ошибка при {context}:")
        print(f"   {error}")
        print(f"   Пропускаем и продолжаем обработку...")


class StatisticsObserver(IProgressObserver):
    """
    Наблюдатель для сбора статистики обработки
    Демонстрирует возможность использования нескольких наблюдателей
    """

    def __init__(self):
        """Инициализация счетчиков статистики"""
        self.total_videos = 0
        self.processed_videos = 0
        self.failed_videos = 0
        self.total_duration = 0.0
        self.total_words = 0

    def on_start(self, total_videos: int) -> None:
        """Вызывается при начале обработки"""
        self.total_videos = total_videos

    def on_video_start(self, index: int, total: int, url: str) -> None:
        """Вызывается при начале обработки видео"""
        pass

    def on_download_start(self, url: str) -> None:
        """Вызывается при начале скачивания"""
        pass

    def on_download_complete(self, video_info: VideoInfo) -> None:
        """Вызывается при завершении скачивания"""
        pass

    def on_transcription_start(self, model_size: str) -> None:
        """Вызывается при начале транскрибации"""
        pass

    def on_transcription_complete(self, result: TranscriptionResult) -> None:
        """Вызывается при завершении транскрибации"""
        self.total_duration += result.duration
        self.total_words += result.get_word_count()

    def on_video_complete(self, index: int, total: int) -> None:
        """Вызывается при завершении обработки видео"""
        self.processed_videos += 1

    def on_complete(self, total_videos: int) -> None:
        """Вызывается при завершении всей обработки"""
        print("\n" + "=" * 70)
        print("СТАТИСТИКА ОБРАБОТКИ:")
        print("=" * 70)
        print(f"  Всего видео: {self.total_videos}")
        print(f"  Обработано успешно: {self.processed_videos}")
        print(f"  Ошибок: {self.failed_videos}")
        print(f"  Общая длительность: {self.total_duration:.2f} сек")
        print(f"  Общее количество слов: {self.total_words}")
        if self.processed_videos > 0:
            print(f"  Среднее слов на видео: {self.total_words // self.processed_videos}")
        print("=" * 70)

    def on_error(self, error: Exception, context: str) -> None:
        """Вызывается при возникновении ошибки"""
        self.failed_videos += 1