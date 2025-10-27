"""
Реализации загрузчиков видео (Strategy pattern)
Каждый класс реализует интерфейс IDownloader
"""

import os                                               # Модуль для работы с путями и файлами
from typing import Tuple, Optional, Dict, Any, List     # Типы для аннотаций
import yt_dlp                                           # Библиотека для скачивания видео с YouTube
from interfaces import IDownloader                      # Импортируем интерфейс загрузчика
from models import VideoInfo                            # Импортируем модель данных о видео


class YouTubeDownloader(IDownloader):
    """
    Загрузчик для YouTube видео
    Реализует Strategy pattern для загрузки из YouTube
    """

    def __init__(self) -> None:
        """Инициализация с общими настройками для обхода блокировок"""
        self._common_opts: Dict[str, Any] = {           # Словарь с общими настройками для yt-dlp
            'quiet': False,                             # Показывать прогресс скачивания
            'extractor_args': {                         # Дополнительные аргументы для экстрактора
                'youtube': {                            # Настройки специфичные для YouTube
                    'player_client': ['android', 'web'], # Использовать клиенты android и web
                    'skip': ['hls', 'dash']             # Пропускать HLS и DASH форматы
                }
            },
            'http_headers': {                           # HTTP заголовки для запросов
                'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36',  # Эмулируем браузер
                'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8',   # Типы контента
                'Accept-Language': 'en-us,en;q=0.5',    # Предпочитаемый язык
                'Sec-Fetch-Mode': 'navigate',           # Режим запроса
            },
        }

    def download(self, url: str, output_folder: str,
                 keep_video: bool, keep_audio: bool, video_no_audio: bool = False) -> Tuple[str, Optional[str], VideoInfo]:
        """
        Скачивает видео и аудио из YouTube

        Args:
            url: URL YouTube видео
            output_folder: Папка для сохранения
            keep_video: Сохранять ли видео
            keep_audio: Сохранять ли аудио
            video_no_audio: Скачивать видео БЕЗ звуковой дорожки (только изображение) (НОВОЕ!)

        Returns:
            Кортеж (путь к аудио для обработки, путь к видео, информация о видео)
        """
        print(f"\nСкачивание из YouTube: {url}")         # Выводим URL для скачивания

        video_title: Optional[str] = None               # Инициализируем переменную для названия
        video_file: Optional[str] = None                # Инициализируем переменную для пути к видео
        audio_file: Optional[str] = None                # Инициализируем переменную для пути к аудио

        try:                                            # Обрабатываем возможные ошибки
            # Шаг 1: Скачиваем видео (если нужно)
            if keep_video:                              # Проверяем, нужно ли сохранять видео
                if video_no_audio:                      # Если нужно видео БЕЗ звука (НОВОЕ!)
                    video_file, video_title = self._download_video_no_audio(url, output_folder)  # Скачиваем только видеодорожку
                else:                                   # Если нужно видео СО звуком
                    video_file, video_title = self._download_video(url, output_folder)  # Скачиваем полное видео

            # Шаг 2: Скачиваем аудио для транскрипции
            audio_file, title = self._download_audio(url, output_folder, keep_audio)  # Скачиваем аудио

            if not video_title:                         # Если название не получено из видео
                video_title = title                     # Используем название из аудио

            # Создаем объект VideoInfo
            video_info: VideoInfo = VideoInfo(url=url, title=video_title)  # Создаем объект с информацией о видео

            print(f"✓ Аудио для обработки готово: {audio_file}")  # Подтверждаем успех
            return audio_file, video_file, video_info   # Возвращаем кортеж с результатами

        except Exception as e:                          # Перехватываем любые исключения
            print(f"\n❌ Ошибка при скачивании: {e}")   # Выводим сообщение об ошибке
            raise                                       # Пробрасываем исключение выше

    def _download_video(self, url: str, output_folder: str) -> Tuple[str, str]:
        """
        Скачивает видео с аудио (полное видео)

        Args:
            url: URL YouTube видео
            output_folder: Папка для сохранения

        Returns:
            Кортеж (путь к видео файлу, название видео)
        """
        print("\n[1/3] Скачивание полного видео с аудио...")   # Информируем о начале скачивания

        video_opts: Dict[str, Any] = {                  # Настройки для скачивания видео
            **self._common_opts,                        # Распаковываем общие настройки
            'format': 'bestvideo[ext=mp4]+bestaudio[ext=m4a]/best',  # Лучшее видео mp4 + аудио m4a, или лучший готовый формат
            'merge_output_format': 'mp4',               # Автоматически объединяем потоки в MP4
            'outtmpl': os.path.join(output_folder, 'video.%(ext)s'),  # Шаблон имени выходного файла
        }

        with yt_dlp.YoutubeDL(video_opts) as ydl:       # Создаем объект YoutubeDL с настройками
            info: Dict[str, Any] = ydl.extract_info(url, download=True) # Извлекаем инфо и скачиваем видео (yt-dlp автоматически объединяет потоки)
            video_title: str = info.get('title', 'video')    # Получаем название видео из метаданных
            video_file: str = os.path.join(output_folder, "video.mp4")  # Формируем полный путь к файлу (всегда mp4)

        print(f"✓ Полное видео сохранено: {video_file}")       # Подтверждаем успешное сохранение
        return video_file, video_title                  # Возвращаем путь к файлу и название

    def _download_video_no_audio(self, url: str, output_folder: str) -> Tuple[str, str]:
        """
        Скачивает только видеодорожку БЕЗ звука (НОВЫЙ МЕТОД!)

        Args:
            url: URL YouTube видео
            output_folder: Папка для сохранения

        Returns:
            Кортеж (путь к видео файлу без звука, название видео)

        Что делает:
            Скачивает только видеопоток без аудио дорожки.
            Это полезно, когда нужно только изображение без звука.
        """
        print("\n[1/3] Скачивание видео БЕЗ звуковой дорожки...")   # Информируем о начале скачивания

        video_opts: Dict[str, Any] = {                  # Настройки для скачивания только видео
            **self._common_opts,                        # Распаковываем общие настройки
            'format': 'bestvideo[ext=mp4]',             # ТОЛЬКО лучшее видео в формате mp4 (БЕЗ аудио!)
            'outtmpl': os.path.join(output_folder, 'video_no_audio.%(ext)s'),  # Шаблон имени выходного файла
        }

        with yt_dlp.YoutubeDL(video_opts) as ydl:       # Создаем объект YoutubeDL с настройками
            info: Dict[str, Any] = ydl.extract_info(url, download=True) # Извлекаем инфо и скачиваем только видео
            video_title: str = info.get('title', 'video')    # Получаем название видео из метаданных
            video_file: str = os.path.join(output_folder, "video_no_audio.mp4")  # Формируем полный путь к файлу

        print(f"✓ Видео без звука сохранено: {video_file}")    # Подтверждаем успешное сохранение
        return video_file, video_title                  # Возвращаем путь к файлу и название

    def _download_audio(self, url: str, output_folder: str,
                       keep_audio: bool) -> Tuple[str, str]:
        """
        Скачивает и извлекает аудио для транскрипции

        Args:
            url: URL YouTube видео
            output_folder: Папка для сохранения
            keep_audio: Сохранять ли аудио отдельным файлом

        Returns:
            Кортеж (путь к аудио файлу, название видео)
        """
        print(f"\n[2/3] Извлечение аудио для транскрипции...")  # Информируем о начале извлечения аудио

        audio_opts: Dict[str, Any] = {                  # Настройки для скачивания аудио
            **self._common_opts,                        # Распаковываем общие настройки
            'format': 'bestaudio/best',                 # Выбираем лучшее качество аудио
            'postprocessors': [{                        # Постобработка: извлечение аудио
                'key': 'FFmpegExtractAudio',            # Используем FFmpeg для извлечения
                'preferredcodec': 'mp3',                # Конвертируем в MP3 формат
            }],
            'outtmpl': os.path.join(output_folder, 'audio_temp'),  # Шаблон имени временного файла
        }

        with yt_dlp.YoutubeDL(audio_opts) as ydl:       # Создаем объект YoutubeDL для аудио
            info: Dict[str, Any] = ydl.extract_info(url, download=True) # Извлекаем инфо и скачиваем аудио
            video_title: str = info.get('title', 'video')    # Получаем название из метаданных

        audio_temp_file: str = os.path.join(output_folder, "audio_temp.mp3")  # Путь к временному аудио файлу

        # Если нужно сохранить аудио отдельно
        if keep_audio:                                  # Проверяем, нужно ли сохранять аудио
            import shutil                               # Импортируем модуль для копирования файлов
            audio_save: str = os.path.join(output_folder, "audio.mp3")  # Путь для сохранения аудио
            shutil.copy(audio_temp_file, audio_save)    # Копируем временный файл в постоянный
            print(f"✓ Аудио сохранено: {audio_save}")   # Подтверждаем сохранение

        return audio_temp_file, video_title             # Возвращаем путь к временному файлу и название


# Можно легко добавить другие загрузчики, например:
# class VimeoDownloader(IDownloader): ...
# class LocalFileLoader(IDownloader): ...