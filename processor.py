"""
Главный процессор для обработки видео (Facade pattern)

Этот файл содержит класс VideoProcessor - центральный координатор всей системы.
Он упрощает взаимодействие со сложной системой, скрывая детали реализации.

Паттерн Facade (Фасад):
    Предоставляет простой интерфейс к сложной подсистеме.
    Вместо того чтобы вызывать множество методов разных классов,
    мы просто вызываем processor.process_videos(urls).

Паттерн Template Method (Шаблонный метод):
    Метод _process_single_video определяет скелет алгоритма обработки.
"""

# ============================================================================
# ИМПОРТЫ
# ============================================================================

import os                                               # Модуль для работы с файловой системой (пути, проверка существования)
import tempfile                                         # Модуль для создания временных файлов и папок
from typing import List, Tuple, Optional                # Типы для аннотаций: List=список, Tuple=кортеж, Optional=может быть None
from models import ProcessingConfig, ProcessingResult, VideoInfo, TranscriptionResult  # Модели данных (DTO)
from interfaces import IDownloader, ITranscriber, IFileManager, IProgressObserver  # Интерфейсы компонентов


# ============================================================================
# КЛАСС: VideoProcessor (Главный процессор-координатор)
# ============================================================================

class VideoProcessor:
    """
    Фасад для обработки видео

    Этот класс является центральным координатором всей системы.
    Он управляет всем процессом обработки видео от начала до конца:
    1. Скачивание видео
    2. Извлечение аудио
    3. Распознавание речи
    4. Сохранение результатов
    5. Уведомление наблюдателей о прогрессе

    Используемые паттерны:
        - Facade: упрощает сложную систему
        - Observer: уведомляет наблюдателей о событиях
        - Template Method: определяет скелет алгоритма обработки
        - Dependency Injection: получает зависимости через конструктор
    """

    def __init__(self,
                 downloader: IDownloader,
                 transcriber: ITranscriber,
                 file_manager: IFileManager,
                 config: ProcessingConfig) -> None:
        """
        Инициализация процессора

        Сигнатура функции (подробно):
            def - ключевое слово для объявления метода
            __init__ - специальный метод-конструктор (вызывается при создании объекта)
            self - ссылка на создаваемый объект
            downloader: IDownloader - параметр типа IDownloader (загрузчик видео)
            transcriber: ITranscriber - параметр типа ITranscriber (транскрибатор речи)
            file_manager: IFileManager - параметр типа IFileManager (менеджер файлов)
            config: ProcessingConfig - параметр типа ProcessingConfig (конфигурация)
            -> None - метод ничего не возвращает (конструктор создает объект, но не возвращает значение)

        Аргументы:
            downloader: Объект для скачивания видео (реализует интерфейс IDownloader)
            transcriber: Объект для распознавания речи (реализует интерфейс ITranscriber)
            file_manager: Объект для работы с файлами (реализует интерфейс IFileManager)
            config: Объект с настройками обработки

        Что делает:
            Сохраняет все зависимости в приватные атрибуты объекта и проверяет конфигурацию

        Паттерн Dependency Injection:
            Все зависимости передаются снаружи, а не создаются внутри класса.
            Это делает код гибким и тестируемым.
        """
        self._downloader: IDownloader = downloader      # Сохраняем загрузчик видео в приватный атрибут
        self._transcriber: ITranscriber = transcriber   # Сохраняем транскрибатор в приватный атрибут
        self._file_manager: IFileManager = file_manager # Сохраняем менеджер файлов в приватный атрибут
        self._config: ProcessingConfig = config         # Сохраняем конфигурацию в приватный атрибут
        self._observers: List[IProgressObserver] = []   # Создаем пустой список для наблюдателей

        # Проверяем корректность конфигурации
        self._config.validate()                         # Вызываем метод validate() для проверки настроек
                                                        # Если настройки неверные, будет выброшено исключение ValueError

    def attach_observer(self, observer: IProgressObserver) -> None:
        """
        Подписывает наблюдателя на события процессора (Observer pattern)

        Сигнатура функции (подробно):
            def - ключевое слово для объявления метода
            attach_observer - имя метода (присоединить наблюдателя)
            self - ссылка на текущий объект
            observer: IProgressObserver - параметр типа IProgressObserver (наблюдатель)
            -> None - метод ничего не возвращает

        Аргументы:
            observer: Объект наблюдателя (должен реализовывать интерфейс IProgressObserver)

        Что делает:
            Добавляет наблюдателя в список self._observers.
            Теперь этот наблюдатель будет получать уведомления о всех событиях.

        Паттерн Observer:
            Позволяет объектам подписываться на события и получать уведомления.
        """
        self._observers.append(observer)                # Добавляем наблюдателя в конец списка наблюдателей

    def detach_observer(self, observer: IProgressObserver) -> None:
        """
        Отписывает наблюдателя от событий процессора

        Сигнатура функции (подробно):
            def - ключевое слово для объявления метода
            detach_observer - имя метода (отсоединить наблюдателя)
            self - ссылка на текущий объект
            observer: IProgressObserver - параметр типа IProgressObserver (наблюдатель)
            -> None - метод ничего не возвращает

        Аргументы:
            observer: Объект наблюдателя, который нужно отписать

        Что делает:
            Удаляет наблюдателя из списка self._observers.
            Теперь этот наблюдатель НЕ будет получать уведомления.
        """
        self._observers.remove(observer)                # Удаляем наблюдателя из списка (метод remove удаляет первое вхождение)

    def process_videos(self, urls: List[str]) -> List[ProcessingResult]:
        """
        Обрабатывает список видео (главный публичный метод)

        Сигнатура функции (подробно):
            def - ключевое слово для объявления метода
            process_videos - имя метода (обработать видео)
            self - ссылка на текущий объект
            urls: List[str] - параметр типа "список строк" (список URL видео)
            -> List[ProcessingResult] - возвращает список объектов ProcessingResult

        Аргументы:
            urls: Список URL адресов видео для обработки (например, ["https://youtu.be/...", ...])

        Возвращает:
            Список объектов ProcessingResult (по одному для каждого успешно обработанного видео)

        Что делает:
            1. Уведомляет наблюдателей о начале работы
            2. Создает основную папку для результатов
            3. Обрабатывает каждое видео по очереди
            4. Собирает результаты в список
            5. Обрабатывает ошибки (продолжает работу при ошибке на одном видео)
            6. Уведомляет наблюдателей о завершении

        Паттерн Facade:
            Этот метод - главный фасад. Один простой вызов скрывает сложную работу.
        """
        results: List[ProcessingResult] = []            # Создаем пустой список для хранения результатов обработки

        # Шаг 1: Уведомляем всех наблюдателей о начале работы
        self._notify_start(len(urls))                   # Передаем общее количество видео (len возвращает длину списка)

        # Шаг 2: Создаем основную папку для результатов, если её нет
        if not os.path.exists(self._config.output_folder):  # Проверяем, существует ли папка
            os.makedirs(self._config.output_folder)     # Создаем папку со всеми родительскими папками

        # Шаг 3: Обрабатываем каждое видео по очереди
        for index, url in enumerate(urls, 1):           # enumerate возвращает (индекс, элемент), начинаем с 1
                                                        # index будет 1, 2, 3... (а не 0, 1, 2...)
            try:                                        # Пытаемся обработать видео (может возникнуть ошибка)
                # Обрабатываем одно видео
                result: ProcessingResult = self._process_single_video(url, index, len(urls))
                results.append(result)                  # Добавляем результат в список результатов
                self._notify_video_complete(index, len(urls))  # Уведомляем о завершении обработки видео
            except Exception as e:                      # Если возникла любая ошибка
                self._notify_error(e, f"обработке видео {url}")  # Уведомляем наблюдателей об ошибке
                continue                                # Продолжаем обработку следующего видео (не прерываем работу)

        # Шаг 4: Уведомляем всех наблюдателей о завершении всей работы
        self._notify_complete(len(urls))                # Передаем общее количество видео

        # Шаг 5: Возвращаем список всех результатов
        return results                                  # Возвращаем список объектов ProcessingResult

    def _process_single_video(self, url: str, index: int, total: int) -> ProcessingResult:
        """
        Обрабатывает одно видео (Template Method pattern)

        Сигнатура функции (подробно):
            def - ключевое слово для объявления метода
            _process_single_video - имя метода (подчеркивание = приватный метод)
            self - ссылка на текущий объект
            url: str - параметр типа строка (URL видео)
            index: int - параметр типа целое число (номер текущего видео)
            total: int - параметр типа целое число (общее количество видео)
            -> ProcessingResult - возвращает объект ProcessingResult

        Аргументы:
            url: URL адрес видео
            index: Номер текущего видео (1, 2, 3...)
            total: Общее количество видео

        Возвращает:
            Объект ProcessingResult с информацией о результатах обработки

        Что делает:
            Выполняет полный цикл обработки одного видео:
            1. Скачивает видео и аудио
            2. Создает папку для результатов
            3. Распознает речь из аудио
            4. Сохраняет транскрипцию в файл
            5. Перемещает файлы в целевую папку
            6. Выводит статистику

        Паттерн Template Method:
            Этот метод определяет скелет алгоритма (последовательность шагов).
            Каждый шаг реализован в отдельном методе.
        """
        # Шаг 0: Уведомляем наблюдателей о начале обработки этого видео
        self._notify_video_start(index, total, url)     # Передаем номер, общее количество и URL

        # Шаг 1: Скачиваем видео и аудио
        audio_file: str                                 # Объявляем переменную для пути к аудио (будет строка)
        video_file: Optional[str]                       # Объявляем переменную для пути к видео (может быть None)
        video_info: VideoInfo                           # Объявляем переменную для информации о видео
        audio_file, video_file, video_info = self._download_video(url)  # Получаем три значения из метода

        # Шаг 2: Создаем папку для сохранения результатов этого видео
        output_folder: str = self._file_manager.create_output_folder(
            self._config.output_folder,                 # Базовая папка (например, "output")
            video_info.title                            # Название видео (будет использовано как имя папки)
        )

        # Шаг 3: Распознаем речь из аудио файла
        transcription: TranscriptionResult = self._transcribe_audio(audio_file)

        # Шаг 4: Сохраняем транскрипцию в текстовый файл
        transcript_file: str = self._save_transcription(transcription, output_folder)

        # Шаг 5: Перемещаем файлы из временной папки в целевую
        temp_folder: str = os.path.dirname(audio_file)  # os.path.dirname извлекает путь к папке из полного пути к файлу
        final_video: Optional[str]                      # Финальный путь к видео (может быть None)
        final_audio: Optional[str]                      # Финальный путь к аудио (может быть None)
        final_video, final_audio = self._move_files(temp_folder, output_folder, video_file)

        # Шаг 6: Выводим статистику обработки
        self._print_statistics(transcription, output_folder, transcript_file,
                              final_video, final_audio)

        # Шаг 7: Создаем и возвращаем объект с результатами обработки
        return ProcessingResult(                        # Создаем объект ProcessingResult
            video_info=video_info,                      # Информация о видео
            transcription=transcription,                # Результат транскрибации
            output_folder=output_folder,                # Папка с результатами
            video_file=final_video,                     # Путь к видео файлу (или None)
            audio_file=final_audio,                     # Путь к аудио файлу (или None)
            transcript_file=transcript_file             # Путь к файлу транскрипции
        )

    def _download_video(self, url: str) -> Tuple[str, Optional[str], VideoInfo]:
        """
        Скачивает видео и аудио

        Сигнатура функции (подробно):
            def - ключевое слово для объявления метода
            _download_video - имя метода (приватный)
            self - ссылка на текущий объект
            url: str - параметр типа строка (URL видео)
            -> Tuple[str, Optional[str], VideoInfo] - возвращает кортеж из 3 элементов

        Аргументы:
            url: URL адрес видео

        Возвращает:
            Кортеж (путь_к_аудио, путь_к_видео, информация_о_видео)

        Что делает:
            1. Уведомляет наблюдателей о начале скачивания
            2. Создает временную папку
            3. Вызывает загрузчик для скачивания
            4. Уведомляет наблюдателей о завершении скачивания
        """
        self._notify_download_start(url)                # Уведомляем наблюдателей о начале скачивания

        # Объявляем переменные для результатов
        audio_file: str                                 # Путь к аудио файлу (строка)
        video_file: Optional[str]                       # Путь к видео файлу (может быть None)
        video_info: VideoInfo                           # Информация о видео (объект VideoInfo)

        # Вызываем загрузчик для скачивания
        audio_file, video_file, video_info = self._downloader.download(
            url,                                        # URL видео
            tempfile.mkdtemp(dir=self._config.output_folder),  # Создаем временную папку
                                                        # mkdtemp создает уникальную временную папку
            self._config.keep_video,                    # Нужно ли сохранять видео
            self._config.keep_audio,                    # Нужно ли сохранять аудио
            self._config.video_no_audio                 # Скачивать видео без звука (НОВОЕ!)
        )

        self._notify_download_complete(video_info)      # Уведомляем наблюдателей о завершении скачивания
        return audio_file, video_file, video_info       # Возвращаем кортеж из трех значений

    def _transcribe_audio(self, audio_file: str) -> TranscriptionResult:
        """
        Транскрибирует (распознает речь из) аудио файла

        Сигнатура функции (подробно):
            def - ключевое слово
            _transcribe_audio - имя метода (приватный)
            self - ссылка на текущий объект
            audio_file: str - параметр типа строка (путь к аудио файлу)
            -> TranscriptionResult - возвращает объект TranscriptionResult

        Аргументы:
            audio_file: Путь к аудио файлу

        Возвращает:
            Объект TranscriptionResult с результатом распознавания речи

        Что делает:
            1. Уведомляет наблюдателей о начале транскрибации
            2. Вызывает транскрибатор для распознавания речи
            3. Уведомляет наблюдателей о завершении транскрибации
        """
        self._notify_transcription_start(self._config.model_size)  # Уведомляем о начале (передаем размер модели)
        result: TranscriptionResult = self._transcriber.transcribe(audio_file, self._config.language)  # Распознаем речь
        self._notify_transcription_complete(result)     # Уведомляем о завершении (передаем результат)
        return result                                   # Возвращаем результат транскрибации

    def _save_transcription(self, transcription: TranscriptionResult,
                           output_folder: str) -> str:
        """
        Сохраняет транскрипцию в текстовый файл

        Сигнатура функции (подробно):
            def - ключевое слово
            _save_transcription - имя метода (приватный)
            self - ссылка на текущий объект
            transcription: TranscriptionResult - параметр (результат транскрибации)
            output_folder: str - параметр типа строка (папка для сохранения)
            -> str - возвращает строку (путь к сохраненному файлу)

        Аргументы:
            transcription: Объект с результатом транскрибации
            output_folder: Папка для сохранения файла

        Возвращает:
            Полный путь к сохраненному файлу транскрипции

        Что делает:
            1. Формирует полный путь к файлу
            2. Вызывает менеджер файлов для сохранения
        """
        output_file: str = os.path.join(output_folder, self._config.output_file)  # Формируем полный путь
                                                        # os.path.join объединяет папку и имя файла
        self._file_manager.save_transcription(          # Вызываем менеджер файлов для сохранения
            transcription,                              # Результат транскрибации
            output_file,                                # Путь к файлу
            self._config.include_timestamps             # Нужно ли включать временные метки
        )
        return output_file                              # Возвращаем путь к сохраненному файлу

    def _move_files(self, temp_folder: str, output_folder: str,
                   video_file: Optional[str]) -> Tuple[Optional[str], Optional[str]]:
        """
        Перемещает файлы из временной папки в целевую

        Сигнатура функции (подробно):
            def - ключевое слово
            _move_files - имя метода (приватный)
            self - ссылка на текущий объект
            temp_folder: str - временная папка
            output_folder: str - целевая папка
            video_file: Optional[str] - путь к видео (может быть None)
            -> Tuple[Optional[str], Optional[str]] - возвращает кортеж из двух элементов (оба могут быть None)

        Аргументы:
            temp_folder: Путь к временной папке
            output_folder: Путь к целевой папке
            video_file: Путь к видео файлу (или None)

        Возвращает:
            Кортеж (новый_путь_к_видео, новый_путь_к_аудио)

        Что делает:
            1. Формирует путь к сохраненному аудио файлу
            2. Вызывает менеджер файлов для перемещения
        """
        saved_audio_path: str = os.path.join(temp_folder, "audio.mp3")  # Формируем путь к аудио файлу
        return self._file_manager.move_files(           # Вызываем менеджер файлов и возвращаем результат
            temp_folder,                                # Исходная папка
            output_folder,                              # Целевая папка
            video_file,                                 # Путь к видео
            saved_audio_path,                           # Путь к аудио
            self._config.keep_video,                    # Сохранять ли видео
            self._config.keep_audio                     # Сохранять ли аудио
        )

    def _print_statistics(self, transcription: TranscriptionResult,
                         output_folder: str, transcript_file: str,
                         video_file: Optional[str], audio_file: Optional[str]) -> None:
        """
        Выводит статистику обработки видео в консоль

        Сигнатура функции (подробно):
            def - ключевое слово
            _print_statistics - имя метода (приватный)
            self - ссылка на текущий объект
            transcription: TranscriptionResult - результат транскрибации
            output_folder: str - папка с результатами
            transcript_file: str - путь к файлу транскрипции
            video_file: Optional[str] - путь к видео (может быть None)
            audio_file: Optional[str] - путь к аудио (может быть None)
            -> None - ничего не возвращает

        Аргументы:
            transcription: Объект с результатом транскрибации
            output_folder: Папка с результатами
            transcript_file: Путь к файлу транскрипции
            video_file: Путь к видео файлу (или None)
            audio_file: Путь к аудио файлу (или None)

        Что делает:
            Выводит красиво отформатированную статистику в консоль
        """
        print(f"\n{'=' * 70}")                          # Выводим линию-разделитель
        print("✓ Готово! Результаты:")                  # Заголовок
        print("=" * 70)                                  # Линия-разделитель
        print(f"  📁 Папка с результатами: {output_folder}/")  # Путь к папке
        print(f"  📄 Транскрипция: {transcript_file}")  # Путь к файлу транскрипции

        # Выводим информацию об аудио, если оно сохранено
        if self._config.keep_audio and audio_file:      # Проверяем два условия
            print(f"  🎵 Аудио: {audio_file}")           # Путь к аудио файлу

        # Выводим информацию о видео, если оно сохранено
        if self._config.keep_video and video_file:      # Проверяем два условия
            print(f"  🎬 Видео: {video_file}")           # Путь к видео файлу

        # Выводим статистику транскрипции
        print(f"\n  Статистика:")                       # Подзаголовок
        print(f"    Длительность: {transcription.duration:.2f} секунд")  # Длительность (.2f = 2 знака после запятой)
        print(f"    Количество слов: {transcription.get_word_count()}")  # Количество слов (вызываем метод)
        print(f"    Количество сегментов: {transcription.get_segment_count()}")  # Количество сегментов (вызываем метод)
        print("=" * 70)                                  # Линия-разделитель

    # ========================================================================
    # МЕТОДЫ УВЕДОМЛЕНИЯ НАБЛЮДАТЕЛЕЙ (Observer pattern)
    # ========================================================================
    # Все методы ниже следуют одному паттерну:
    # 1. Перебирают всех наблюдателей в списке self._observers
    # 2. Вызывают соответствующий метод каждого наблюдателя
    # Это реализация паттерна Observer (Наблюдатель)

    def _notify_start(self, total: int) -> None:
        """Уведомляет всех наблюдателей о начале обработки"""
        for observer in self._observers:                # Перебираем всех наблюдателей
            observer.on_start(total)                    # Вызываем метод on_start у каждого

    def _notify_video_start(self, index: int, total: int, url: str) -> None:
        """Уведомляет всех наблюдателей о начале обработки видео"""
        for observer in self._observers:                # Перебираем всех наблюдателей
            observer.on_video_start(index, total, url)  # Вызываем метод on_video_start у каждого

    def _notify_download_start(self, url: str) -> None:
        """Уведомляет всех наблюдателей о начале скачивания"""
        for observer in self._observers:                # Перебираем всех наблюдателей
            observer.on_download_start(url)             # Вызываем метод on_download_start у каждого

    def _notify_download_complete(self, video_info: VideoInfo) -> None:
        """Уведомляет всех наблюдателей о завершении скачивания"""
        for observer in self._observers:                # Перебираем всех наблюдателей
            observer.on_download_complete(video_info)   # Вызываем метод on_download_complete у каждого

    def _notify_transcription_start(self, model_size: str) -> None:
        """Уведомляет всех наблюдателей о начале транскрибации"""
        for observer in self._observers:                # Перебираем всех наблюдателей
            observer.on_transcription_start(model_size) # Вызываем метод on_transcription_start у каждого

    def _notify_transcription_complete(self, result: TranscriptionResult) -> None:
        """Уведомляет всех наблюдателей о завершении транскрибации"""
        for observer in self._observers:                # Перебираем всех наблюдателей
            observer.on_transcription_complete(result)  # Вызываем метод on_transcription_complete у каждого

    def _notify_video_complete(self, index: int, total: int) -> None:
        """Уведомляет всех наблюдателей о завершении обработки видео"""
        for observer in self._observers:                # Перебираем всех наблюдателей
            observer.on_video_complete(index, total)    # Вызываем метод on_video_complete у каждого

    def _notify_complete(self, total: int) -> None:
        """Уведомляет всех наблюдателей о завершении всей обработки"""
        for observer in self._observers:                # Перебираем всех наблюдателей
            observer.on_complete(total)                 # Вызываем метод on_complete у каждого

    def _notify_error(self, error: Exception, context: str) -> None:
        """Уведомляет всех наблюдателей об ошибке"""
        for observer in self._observers:                # Перебираем всех наблюдателей
            observer.on_error(error, context)           # Вызываем метод on_error у каждого