"""
Главный процессор для обработки видео (Facade pattern)
Упрощает взаимодействие с множеством подсистем
"""

import os
import tempfile
from typing import List
from models import ProcessingConfig, ProcessingResult, VideoInfo, TranscriptionResult
from interfaces import IDownloader, ITranscriber, IFileManager, IProgressObserver


class VideoProcessor:
    """
    Фасад для обработки видео
    Использует Facade pattern для упрощения сложной системы
    Координирует работу всех компонентов
    """

    def __init__(self,
                 downloader: IDownloader,
                 transcriber: ITranscriber,
                 file_manager: IFileManager,
                 config: ProcessingConfig):
        """
        Инициализация процессора

        Args:
            downloader: Загрузчик видео (Strategy)
            transcriber: Транскрибатор (Strategy)
            file_manager: Менеджер файлов (Strategy)
            config: Конфигурация обработки
        """
        self._downloader = downloader
        self._transcriber = transcriber
        self._file_manager = file_manager
        self._config = config
        self._observers: List[IProgressObserver] = []

        # Валидация конфигурации
        self._config.validate()

    def attach_observer(self, observer: IProgressObserver) -> None:
        """
        Подписывает наблюдателя (Observer pattern)

        Args:
            observer: Наблюдатель прогресса
        """
        self._observers.append(observer)

    def detach_observer(self, observer: IProgressObserver) -> None:
        """
        Отписывает наблюдателя

        Args:
            observer: Наблюдатель прогресса
        """
        self._observers.remove(observer)

    def process_videos(self, urls: List[str]) -> List[ProcessingResult]:
        """
        Обрабатывает список видео

        Args:
            urls: Список URL видео

        Returns:
            Список результатов обработки
        """
        results = []

        # Уведомляем о начале
        self._notify_start(len(urls))

        # Создаем основную папку
        if not os.path.exists(self._config.output_folder):
            os.makedirs(self._config.output_folder)

        # Обрабатываем каждое видео
        for index, url in enumerate(urls, 1):
            try:
                result = self._process_single_video(url, index, len(urls))
                results.append(result)
                self._notify_video_complete(index, len(urls))
            except Exception as e:
                self._notify_error(e, f"обработке видео {url}")
                continue

        # Уведомляем о завершении
        self._notify_complete(len(urls))

        return results

    def _process_single_video(self, url: str, index: int, total: int) -> ProcessingResult:
        """
        Обрабатывает одно видео (Template Method pattern - определяет алгоритм)

        Args:
            url: URL видео
            index: Номер текущего видео
            total: Общее количество видео

        Returns:
            Результат обработки
        """
        # Уведомляем о начале обработки видео
        self._notify_video_start(index, total, url)

        # Шаг 1: Скачивание
        audio_file, video_file, video_info = self._download_video(url)

        # Шаг 2: Создание папки для результатов
        output_folder = self._file_manager.create_output_folder(
            self._config.output_folder,
            video_info.title
        )

        # Шаг 3: Транскрибация
        transcription = self._transcribe_audio(audio_file)

        # Шаг 4: Сохранение транскрипции
        transcript_file = self._save_transcription(transcription, output_folder)

        # Шаг 5: Перемещение файлов
        temp_folder = os.path.dirname(audio_file)
        final_video, final_audio = self._move_files(
            temp_folder, output_folder, video_file
        )

        # Шаг 6: Вывод статистики
        self._print_statistics(transcription, output_folder, transcript_file,
                              final_video, final_audio)

        # Создаем результат
        return ProcessingResult(
            video_info=video_info,
            transcription=transcription,
            output_folder=output_folder,
            video_file=final_video,
            audio_file=final_audio,
            transcript_file=transcript_file
        )

    def _download_video(self, url: str) -> tuple:
        """Скачивает видео"""
        self._notify_download_start(url)
        audio_file, video_file, video_info = self._downloader.download(
            url,
            tempfile.mkdtemp(dir=self._config.output_folder),
            self._config.keep_video,
            self._config.keep_audio
        )
        self._notify_download_complete(video_info)
        return audio_file, video_file, video_info

    def _transcribe_audio(self, audio_file: str) -> TranscriptionResult:
        """Транскрибирует аудио"""
        self._notify_transcription_start(self._config.model_size)
        result = self._transcriber.transcribe(audio_file, self._config.language)
        self._notify_transcription_complete(result)
        return result

    def _save_transcription(self, transcription: TranscriptionResult,
                           output_folder: str) -> str:
        """Сохраняет транскрипцию"""
        output_file = os.path.join(output_folder, self._config.output_file)
        self._file_manager.save_transcription(
            transcription, output_file, self._config.include_timestamps
        )
        return output_file

    def _move_files(self, temp_folder: str, output_folder: str,
                   video_file: str) -> tuple:
        """Перемещает файлы в целевую папку"""
        saved_audio_path = os.path.join(temp_folder, "audio.mp3")
        return self._file_manager.move_files(
            temp_folder, output_folder, video_file, saved_audio_path,
            self._config.keep_video, self._config.keep_audio
        )

    def _print_statistics(self, transcription: TranscriptionResult,
                         output_folder: str, transcript_file: str,
                         video_file: str, audio_file: str) -> None:
        """Выводит статистику обработки"""
        print("\n" + "=" * 70)
        print("✓ Готово! Результаты:")
        print("=" * 70)
        print(f"  📁 Папка с результатами: {output_folder}/")
        print(f"  📄 Транскрипция: {transcript_file}")
        if self._config.keep_audio and audio_file:
            print(f"  🎵 Аудио: {audio_file}")
        if self._config.keep_video and video_file:
            print(f"  🎬 Видео: {video_file}")
        print(f"\n  Статистика:")
        print(f"    Длительность: {transcription.duration:.2f} секунд")
        print(f"    Количество слов: {transcription.get_word_count()}")
        print(f"    Количество сегментов: {transcription.get_segment_count()}")
        print("=" * 70)

    # Методы уведомления наблюдателей (Observer pattern)
    def _notify_start(self, total: int) -> None:
        for observer in self._observers:
            observer.on_start(total)

    def _notify_video_start(self, index: int, total: int, url: str) -> None:
        for observer in self._observers:
            observer.on_video_start(index, total, url)

    def _notify_download_start(self, url: str) -> None:
        for observer in self._observers:
            observer.on_download_start(url)

    def _notify_download_complete(self, video_info: VideoInfo) -> None:
        for observer in self._observers:
            observer.on_download_complete(video_info)

    def _notify_transcription_start(self, model_size: str) -> None:
        for observer in self._observers:
            observer.on_transcription_start(model_size)

    def _notify_transcription_complete(self, result: TranscriptionResult) -> None:
        for observer in self._observers:
            observer.on_transcription_complete(result)

    def _notify_video_complete(self, index: int, total: int) -> None:
        for observer in self._observers:
            observer.on_video_complete(index, total)

    def _notify_complete(self, total: int) -> None:
        for observer in self._observers:
            observer.on_complete(total)

    def _notify_error(self, error: Exception, context: str) -> None:
        for observer in self._observers:
            observer.on_error(error, context)