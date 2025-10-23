#!/usr/bin/env python3
"""
YouTube to Text Converter - ООП версия
Главный файл для запуска приложения

Архитектура основана на паттернах проектирования:
- Strategy: для загрузчиков, транскрибаторов и менеджеров файлов
- Observer: для отслеживания прогресса
- Facade: для упрощения взаимодействия
- DTO (Data Transfer Object): для передачи данных
"""

import sys                                              # Системные функции (для exit)
from models import ProcessingConfig                     # Импортируем класс конфигурации
from downloaders import YouTubeDownloader               # Импортируем загрузчик YouTube
from transcribers import WhisperTranscriber             # Импортируем транскрибатор Whisper
from file_manager import LocalFileManager               # Импортируем менеджер файлов
from observers import ConsoleProgressObserver, StatisticsObserver  # Импортируем наблюдателей
from processor import VideoProcessor                    # Импортируем главный процессор (Facade)


def main():
    """Главная функция приложения"""
    # Импортируем конфигурацию из config.py
    try:                                                # Пытаемся импортировать config
        import config                                   # Импортируем файл config.py
    except ImportError:                                 # Если файл не найден
        print("=" * 70)                                 # Выводим разделитель
        print("ОШИБКА: Файл config.py не найден!")     # Сообщение об ошибке
        print("=" * 70)                                 # Выводим разделитель
        print("\nСоздайте файл config.py в той же папке, что и этот скрипт.")  # Инструкция
        print("Пример содержимого config.py:")         # Заголовок примера
        print("\nVIDEO_URLS = ['https://youtu.be/kW4KKt_AFk4']")  # Пример: список URL
        print("MODEL_SIZE = 'base'")                    # Пример: размер модели
        print("LANGUAGE = None")                        # Пример: язык (автоопределение)
        print("OUTPUT_FILE = 'transcript.txt'")         # Пример: имя файла результата
        print("INCLUDE_TIMESTAMPS = False")             # Пример: временные метки
        print("KEEP_VIDEO = True")                      # Пример: сохранять видео
        print("KEEP_AUDIO = True")                      # Пример: сохранять аудио
        print("OUTPUT_FOLDER = 'output'")               # Пример: папка для результатов
        print("\n" + "=" * 70)                          # Выводим разделитель
        sys.exit(1)                                     # Выходим с кодом ошибки 1

    # Создаем конфигурацию (можно использовать Builder pattern)
    processing_config = ProcessingConfig(               # Создаем объект конфигурации
        model_size=config.MODEL_SIZE,                   # Передаем размер модели из config
        language=config.LANGUAGE,                       # Передаем язык из config
        output_folder=config.OUTPUT_FOLDER,             # Передаем папку для результатов
        output_file=config.OUTPUT_FILE,                 # Передаем имя файла транскрипции
        include_timestamps=config.INCLUDE_TIMESTAMPS,   # Передаем флаг временных меток
        keep_video=config.KEEP_VIDEO,                   # Передаем флаг сохранения видео
        keep_audio=config.KEEP_AUDIO                    # Передаем флаг сохранения аудио
    )

    # Создаем компоненты (Dependency Injection pattern)
    downloader = YouTubeDownloader()                    # Создаем загрузчик YouTube (Strategy)
    transcriber = WhisperTranscriber(config.MODEL_SIZE) # Создаем транскрибатор Whisper (Strategy)
    file_manager = LocalFileManager()                   # Создаем менеджер файлов (Strategy)

    # Создаем процессор (Facade pattern)
    processor = VideoProcessor(                         # Создаем главный процессор (Facade)
        downloader=downloader,                          # Внедряем зависимость: загрузчик
        transcriber=transcriber,                        # Внедряем зависимость: транскрибатор
        file_manager=file_manager,                      # Внедряем зависимость: менеджер файлов
        config=processing_config                        # Внедряем зависимость: конфигурация
    )

    # Подписываем наблюдателей (Observer pattern)
    console_observer = ConsoleProgressObserver()        # Создаем наблюдателя для консольного вывода
    statistics_observer = StatisticsObserver()          # Создаем наблюдателя для сбора статистики

    processor.attach_observer(console_observer)         # Подписываем консольного наблюдателя
    processor.attach_observer(statistics_observer)      # Подписываем наблюдателя статистики

    # Выводим информацию о настройках
    print(f"\nНастройки загружены из файла config.py") # Информируем о загрузке конфига
    print(f"Модель: {config.MODEL_SIZE}")               # Выводим размер модели
    print(f"Язык: {'автоопределение' if config.LANGUAGE is None else config.LANGUAGE}")  # Выводим язык
    print(f"Количество видео для обработки: {len(config.VIDEO_URLS)}")  # Выводим количество видео

    # Обрабатываем видео
    try:                                                # Обрабатываем возможные ошибки
        results = processor.process_videos(config.VIDEO_URLS)  # Запускаем обработку всех видео

        # Результаты уже выведены наблюдателями
        # Можно дополнительно сохранить в лог или базу данных

    except Exception as e:                              # Перехватываем любые исключения
        print(f"\n❌ Критическая ошибка: {e}")          # Выводим сообщение об ошибке
        sys.exit(1)                                     # Выходим с кодом ошибки 1


if __name__ == "__main__":                             # Проверяем, запущен ли скрипт напрямую
    main()                                              # Вызываем главную функцию