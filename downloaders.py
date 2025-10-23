"""
Реализации загрузчиков видео (Strategy pattern)
Каждый класс реализует интерфейс IDownloader
"""

import os                                               # Модуль для работы с путями и файлами
import sys                                              # Системные функции и параметры
from typing import Tuple, Optional                      # Типы для аннотаций
import yt_dlp                                           # Библиотека для скачивания видео с YouTube
from interfaces import IDownloader                      # Импортируем интерфейс загрузчика
from models import VideoInfo                            # Импортируем модель данных о видео


class YouTubeDownloader(IDownloader):
    """
    Загрузчик для YouTube видео
    Реализует Strategy pattern для загрузки из YouTube
    """

    def __init__(self):
        """Инициализация с общими настройками для обхода блокировок"""
        self._common_opts = {                           # Словарь с общими настройками для yt-dlp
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
                 keep_video: bool, keep_audio: bool) -> Tuple[str, Optional[str], VideoInfo]:
        """
        Скачивает видео и аудио из YouTube

        Args:
            url: URL YouTube видео
            output_folder: Папка для сохранения
            keep_video: Сохранять ли видео
            keep_audio: Сохранять ли аудио

        Returns:
            Кортеж (путь к аудио для обработки, путь к видео, информация о видео)
        """
        print(f"\nСкачивание из YouTube: {url}")         # Выводим URL для скачивания

        video_title = None                              # Инициализируем переменную для названия
        video_file = None                               # Инициализируем переменную для пути к видео
        audio_file = None                               # Инициализируем переменную для пути к аудио

        try:                                            # Обрабатываем возможные ошибки
            # Шаг 1: Скачиваем видео (если нужно)
            if keep_video:                              # Проверяем, нужно ли сохранять видео
                video_file, video_title = self._download_video(url, output_folder)  # Скачиваем видео

            # Шаг 2: Скачиваем аудио для транскрипции
            audio_file, title = self._download_audio(url, output_folder, keep_audio)  # Скачиваем аудио

            if not video_title:                         # Если название не получено из видео
                video_title = title                     # Используем название из аудио

            # Создаем объект VideoInfo
            video_info = VideoInfo(url=url, title=video_title)  # Создаем объект с информацией о видео

            print(f"✓ Аудио для обработки готово: {audio_file}")  # Подтверждаем успех
            return audio_file, video_file, video_info   # Возвращаем кортеж с результатами

        except Exception as e:                          # Перехватываем любые исключения
            print(f"\n❌ Ошибка при скачивании: {e}")   # Выводим сообщение об ошибке
            raise                                       # Пробрасываем исключение выше

    def _download_video(self, url: str, output_folder: str) -> Tuple[str, str]:
        """Скачивает видео с аудио"""
        print("\n[1/2] Скачивание видео с аудио...")   # Информируем о начале скачивания

        video_opts = {                                  # Настройки для скачивания видео
            **self._common_opts,                        # Распаковываем общие настройки
            'format': 'bestvideo[ext=mp4]+bestaudio[ext=m4a]/best[ext=mp4]/best',  # Формат: лучшее видео+аудио
            'outtmpl': os.path.join(output_folder, 'video.%(ext)s'),  # Шаблон имени выходного файла
        }

        with yt_dlp.YoutubeDL(video_opts) as ydl:       # Создаем объект YoutubeDL с настройками
            info = ydl.extract_info(url, download=True) # Извлекаем инфо и скачиваем видео
            video_title = info.get('title', 'video')    # Получаем название видео из метаданных
            ext = info.get('ext', 'mp4')                # Получаем расширение файла
            video_file = os.path.join(output_folder, f"video.{ext}")  # Формируем полный путь к файлу

        print(f"✓ Видео сохранено: {video_file}")       # Подтверждаем успешное сохранение
        return video_file, video_title                  # Возвращаем путь к файлу и название

    def _download_audio(self, url: str, output_folder: str,
                       keep_audio: bool) -> Tuple[str, str]:
        """Скачивает и извлекает аудио"""
        print(f"\n[2/2] Извлечение аудио для транскрипции...")  # Информируем о начале извлечения аудио

        audio_opts = {                                  # Настройки для скачивания аудио
            **self._common_opts,                        # Распаковываем общие настройки
            'format': 'bestaudio/best',                 # Выбираем лучшее качество аудио
            'postprocessors': [{                        # Постобработка: извлечение аудио
                'key': 'FFmpegExtractAudio',            # Используем FFmpeg для извлечения
                'preferredcodec': 'mp3',                # Конвертируем в MP3 формат
            }],
            'outtmpl': os.path.join(output_folder, 'audio_temp'),  # Шаблон имени временного файла
        }

        with yt_dlp.YoutubeDL(audio_opts) as ydl:       # Создаем объект YoutubeDL для аудио
            info = ydl.extract_info(url, download=True) # Извлекаем инфо и скачиваем аудио
            video_title = info.get('title', 'video')    # Получаем название из метаданных

        audio_temp_file = os.path.join(output_folder, "audio_temp.mp3")  # Путь к временному аудио файлу

        # Если нужно сохранить аудио отдельно
        if keep_audio:                                  # Проверяем, нужно ли сохранять аудио
            import shutil                               # Импортируем модуль для копирования файлов
            audio_save = os.path.join(output_folder, "audio.mp3")  # Путь для сохранения аудио
            shutil.copy(audio_temp_file, audio_save)    # Копируем временный файл в постоянный
            print(f"✓ Аудио сохранено: {audio_save}")   # Подтверждаем сохранение

        return audio_temp_file, video_title             # Возвращаем путь к временному файлу и название


# Можно легко добавить другие загрузчики, например:
# class VimeoDownloader(IDownloader): ...
# class LocalFileLoader(IDownloader): ...