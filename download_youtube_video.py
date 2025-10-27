#!/usr/bin/env python3
"""
Скрипт для скачивания видео с YouTube
Скачивает видео в лучшем качестве в формате MP4
"""

import os
import sys
import re
import yt_dlp

# Импортируем настройки из файла config.py
try:
    import config
except ImportError:
    print("=" * 70)
    print("ОШИБКА: Файл config.py не найден!")
    print("=" * 70)
    print("\nСоздайте файл config.py в той же папке, что и этот скрипт.")
    print("Пример содержимого config.py:")
    print("\nVIDEO_URLS = ['https://youtu.be/kW4KKt_AFk4']")
    print("OUTPUT_FOLDER = 'output'")
    print(f"\n{'=' * 70}")
    sys.exit(1)

# ============================================================================


def sanitize_filename(filename):
    """
    Удаляет из названия файла недопустимые символы для Windows/Linux
    """
    # Заменяем недопустимые символы на подчеркивание
    filename = re.sub(r'[<>:"/\\|?*]', '_', filename)
    # Удаляем точки в конце (Windows не разрешает)
    filename = filename.rstrip('.')
    # Ограничиваем длину названия
    filename = filename[:200]
    return filename.strip()


def download_youtube_video(youtube_url, output_folder="."):
    """
    Скачивает видео из YouTube

    Args:
        youtube_url: URL YouTube видео
        output_folder: Папка для сохранения файлов

    Returns:
        Путь к скачанному видео файлу
    """
    print(f"\nСкачивание из YouTube: {youtube_url}")

    # Общие настройки для обхода блокировок
    common_opts = {
        'quiet': False,
        'extractor_args': {
            'youtube': {
                'player_client': ['android', 'web'],
                'skip': ['hls', 'dash']
            }
        },
        'http_headers': {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
            'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8',
            'Accept-Language': 'en-us,en;q=0.5',
            'Sec-Fetch-Mode': 'navigate',
        },
    }

    video_title = None
    video_file = None

    try:
        # Получаем информацию о видео
        print("\nПолучение информации о видео...")
        with yt_dlp.YoutubeDL(common_opts) as ydl:
            info = ydl.extract_info(youtube_url, download=False)
            video_title = info.get('title', 'video')

        # Создаем папку с названием видео
        clean_title = sanitize_filename(video_title)
        video_folder = os.path.join(output_folder, clean_title)

        # Проверяем, существует ли уже такая папка
        if os.path.exists(video_folder):
            import time
            timestamp = int(time.time())
            video_folder = os.path.join(output_folder, f"{clean_title}_{timestamp}")

        os.makedirs(video_folder, exist_ok=True)
        print(f"✓ Создана папка для видео: {video_folder}")
        print(f"✓ Название видео: {video_title}")

        # Скачиваем видео
        print("\nСкачивание видео...")
        video_opts = {
            **common_opts,
            'format': 'bestvideo[ext=mp4]+bestaudio[ext=m4a]/best',
            'merge_output_format': 'mp4',
            'outtmpl': os.path.join(video_folder, '%(title)s.%(ext)s'),
        }

        with yt_dlp.YoutubeDL(video_opts) as ydl:
            ydl.download([youtube_url])

        # Находим скачанный файл
        video_file = os.path.join(video_folder, f"{clean_title}.mp4")

        # Если файл не найден, ищем любой .mp4 файл в папке
        if not os.path.exists(video_file):
            for file in os.listdir(video_folder):
                if file.endswith('.mp4'):
                    video_file = os.path.join(video_folder, file)
                    break

        print(f"✓ Видео сохранено: {video_file}")
        return video_file

    except Exception as e:
        print(f"\n❌ Ошибка при скачивании: {e}")
        sys.exit(1)


def main():
    """
    Основная функция - скачивает список видео из config.py
    """
    print("=" * 70)
    print("YouTube Video Downloader")
    print("=" * 70)
    print(f"\nНастройки загружены из файла config.py")
    print(f"Количество видео для скачивания: {len(config.VIDEO_URLS)}")

    # Создаем основную папку output, если ее еще нет
    if not os.path.exists(config.OUTPUT_FOLDER):
        os.makedirs(config.OUTPUT_FOLDER)
        print(f"✓ Создана основная папка: {config.OUTPUT_FOLDER}")

    # Скачиваем каждое видео из списка
    for index, video_url in enumerate(config.VIDEO_URLS, 1):
        print(f"\n\n{'='*70}")
        print(f"ВИДЕО {index} из {len(config.VIDEO_URLS)}")
        print(f"{'='*70}")

        try:
            download_youtube_video(
                youtube_url=video_url,
                output_folder=config.OUTPUT_FOLDER
            )
        except Exception as e:
            print(f"\n❌ Ошибка при скачивании видео {video_url}:")
            print(f"   {e}")
            print(f"   Пропускаем это видео и продолжаем...")
            continue

    print(f"\n\n{'='*70}")
    print("ВСЕ ВИДЕО СКАЧАНЫ!")
    print(f"{'='*70}")


if __name__ == "__main__":
    main()
