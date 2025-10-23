"""
Менеджер файлов для организации и сохранения результатов
"""

import os                                               # Модуль для работы с путями и файловой системой
import shutil                                           # Модуль для операций с файлами (копирование, перемещение)
import time                                             # Модуль для работы со временем
from typing import Optional, Tuple                      # Типы для аннотаций
from interfaces import IFileManager                     # Импортируем интерфейс менеджера файлов
from models import TranscriptionResult, VideoInfo       # Импортируем модели данных


class LocalFileManager(IFileManager):
    """
    Менеджер для работы с локальной файловой системой
    Реализует паттерн Strategy для управления файлами
    """

    def create_output_folder(self, base_folder: str, video_title: str) -> str:
        """
        Создает папку для результатов обработки видео

        Args:
            base_folder: Базовая папка (например, "output")
            video_title: Название видео

        Returns:
            Путь к созданной папке
        """
        # Создаем базовую папку, если её нет
        if not os.path.exists(base_folder):             # Проверяем, существует ли базовая папка
            os.makedirs(base_folder)                    # Создаем базовую папку со всеми родительскими

        # Очищаем название для использования в имени папки
        clean_title = self._sanitize_folder_name(video_title)  # Очищаем название от недопустимых символов

        # Формируем путь к папке видео
        video_folder = os.path.join(base_folder, clean_title)  # Объединяем базовую папку и название

        # Проверяем, существует ли уже такая папка
        if os.path.exists(video_folder):                # Если папка с таким именем уже существует
            # Добавляем временную метку для уникальности
            timestamp = int(time.time())                # Получаем текущее время в секундах (Unix timestamp)
            video_folder = os.path.join(base_folder, f"{clean_title}_{timestamp}")  # Добавляем timestamp к имени

        # Создаем папку
        os.makedirs(video_folder)                       # Создаем папку для видео
        print(f"✓ Создана папка для видео: {video_folder}")  # Информируем о создании

        return video_folder                             # Возвращаем путь к созданной папке

    def save_transcription(self, result: TranscriptionResult,
                          output_file: str, include_timestamps: bool) -> None:
        """
        Сохраняет транскрипцию в файл

        Args:
            result: Результат транскрибации
            output_file: Полный путь к файлу
            include_timestamps: Включать ли временные метки
        """
        with open(output_file, "w", encoding="utf-8") as f:  # Открываем файл для записи в кодировке UTF-8
            if include_timestamps:                      # Если нужно включать временные метки
                # Сохраняем с временными метками
                for segment in result.segments:         # Перебираем все сегменты транскрипции
                    start_time = segment["start"]       # Извлекаем время начала сегмента
                    end_time = segment["end"]           # Извлекаем время окончания сегмента
                    text = segment["text"]              # Извлекаем текст сегмента
                    f.write(f"[{start_time:.2f} -> {end_time:.2f}] {text}\n")  # Записываем с метками времени
            else:                                       # Если временные метки не нужны
                # Сохраняем только текст
                f.write(result.text)                    # Записываем весь текст целиком

        print(f"\n✓ Текст сохранен в файл: {output_file}")  # Подтверждаем сохранение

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
        new_video_path = None                           # Инициализируем переменную для нового пути видео
        new_audio_path = None                           # Инициализируем переменную для нового пути аудио

        # Перемещаем видео файл, если он есть
        if video_file and os.path.exists(video_file) and keep_video:  # Проверяем все условия
            new_video_path = os.path.join(dest_folder, os.path.basename(video_file))  # Формируем новый путь
            shutil.move(video_file, new_video_path)     # Перемещаем видео файл
            print(f"✓ Видео перемещено: {new_video_path}")  # Информируем об успехе

        # Перемещаем аудио файл, если он есть
        saved_audio_path = os.path.join(source_folder, "audio.mp3")  # Формируем путь к сохраненному аудио
        if keep_audio and os.path.exists(saved_audio_path):  # Проверяем, нужно ли сохранять и существует ли файл
            new_audio_path = os.path.join(dest_folder, "audio.mp3")  # Формируем новый путь для аудио
            shutil.move(saved_audio_path, new_audio_path)  # Перемещаем аудио файл
            print(f"✓ Аудио перемещено: {new_audio_path}")  # Информируем об успехе

        # Удаляем временную папку
        shutil.rmtree(source_folder)                    # Рекурсивно удаляем временную папку со всем содержимым
        print(f"✓ Временная папка удалена")             # Подтверждаем удаление

        return new_video_path, new_audio_path           # Возвращаем кортеж с новыми путями

    @staticmethod
    def _sanitize_folder_name(filename: str) -> str:
        """Очищает название от недопустимых символов"""
        import re                                       # Импортируем модуль регулярных выражений
        # Заменяем недопустимые символы на подчеркивание
        filename = re.sub(r'[<>:"/\\|?*]', '_', filename)  # Заменяем все запрещенные символы на _
        # Удаляем точки в конце
        filename = filename.rstrip('.')                 # Убираем точки справа (недопустимы в конце имени)
        # Ограничиваем длину
        filename = filename[:200]                       # Обрезаем название до 200 символов
        return filename.strip()                         # Убираем пробелы по краям и возвращаем