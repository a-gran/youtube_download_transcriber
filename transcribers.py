"""
Реализации транскрибаторов (Strategy pattern)
Каждый класс реализует интерфейс ITranscriber
"""

import whisper                                          # Библиотека OpenAI Whisper для распознавания речи
from typing import Optional, Dict, Any, List            # Типы для аннотаций
from interfaces import ITranscriber                     # Импортируем интерфейс транскрибатора
from models import TranscriptionResult                  # Импортируем модель результата транскрибации


class WhisperTranscriber(ITranscriber):
    """
    Транскрибатор на основе OpenAI Whisper
    Реализует Strategy pattern для транскрибации
    Использует Singleton pattern для модели (ленивая инициализация)
    """

    def __init__(self, model_size: str = "base") -> None:
        """
        Инициализация транскрибатора

        Args:
            model_size: Размер модели Whisper (tiny, base, small, medium, large)
        """
        self._model_size: str = model_size              # Сохраняем размер модели
        self._model: Optional[whisper.Whisper] = None   # Ленивая загрузка модели (Lazy Loading pattern)

    def transcribe(self, audio_file: str, language: Optional[str] = None) -> TranscriptionResult:
        """
        Транскрибирует аудио файл с помощью Whisper

        Args:
            audio_file: Путь к аудио файлу
            language: Язык (ru, en или None для автоопределения)

        Returns:
            Результат транскрибации
        """
        # Загружаем модель при первом использовании (Lazy Loading)
        if self._model is None:                         # Проверяем, загружена ли модель
            self._load_model()                          # Загружаем модель при первом вызове

        # Подготовка параметров
        options = self._prepare_options(language)       # Подготавливаем параметры для Whisper

        # Выполняем транскрибацию
        print(f"Начинаю распознавание речи...")         # Информируем о начале
        print("Это может занять некоторое время в зависимости от длины видео...\n")  # Предупреждение

        result = self._model.transcribe(audio_file, **options)  # Вызываем Whisper с распаковкой параметров

        # Проверяем язык
        self._check_language(result)                    # Проверяем, поддерживается ли язык

        # Создаем объект результата
        return self._create_result(result)              # Создаем и возвращаем объект TranscriptionResult

    def _load_model(self) -> None:
        """Загружает модель Whisper (Lazy Loading pattern)"""
        print(f"\nЗагрузка модели Whisper '{self._model_size}'...")  # Информируем о загрузке
        self._model = whisper.load_model(self._model_size)  # Загружаем модель указанного размера

    def _prepare_options(self, language: Optional[str]) -> Dict[str, Any]:
        """Подготавливает параметры для транскрибации"""
        # Проверка поддерживаемых языков
        supported_languages: List[Optional[str]] = ["ru", "en", None, "auto"]  # Список поддерживаемых языков
        if language not in supported_languages:         # Проверяем язык
            raise ValueError(f"Язык '{language}' не поддерживается. "  # Выбрасываем исключение
                           f"Используйте: ru, en или auto")

        # Если указан 'auto', используем None
        if language == "auto":                          # Если выбрано автоопределение
            language = None                             # Заменяем "auto" на None

        lang_name: str = self._get_language_name(language)   # Получаем читаемое название языка
        print(f"Язык: {lang_name}")                     # Выводим язык

        # Параметры транскрипции
        options: Dict[str, Any] = {                     # Создаем словарь параметров
            "task": "transcribe",                       # Задача: транскрибация (не перевод)
            "verbose": False,                           # Не выводить подробную информацию
        }

        # Добавляем язык, если указан
        if language is not None:                        # Если язык задан явно
            options["language"] = language              # Добавляем его в параметры

        return options                                  # Возвращаем словарь параметров

    @staticmethod
    def _get_language_name(language: Optional[str]) -> str:
        """Возвращает читаемое название языка"""
        if language is None:                            # Если язык не указан
            return "автоопределение"                    # Возвращаем "автоопределение"
        elif language == "ru":                          # Если русский язык
            return "русский"                            # Возвращаем "русский"
        elif language == "en":                          # Если английский язык
            return "английский"                         # Возвращаем "английский"
        else:                                           # Для остальных языков
            return language                             # Возвращаем код языка как есть

    @staticmethod
    def _check_language(result: Dict[str, Any]) -> None:
        """Проверяет определенный язык и выводит предупреждение если нужно"""
        detected_lang: str = result.get("language", "unknown")  # Получаем определенный язык из результата
        if detected_lang not in ["ru", "en"]:           # Если язык не русский и не английский
            print(f"\n⚠ Внимание: Обнаружен язык '{detected_lang}', "  # Выводим предупреждение
                  f"который не является русским или английским.")
            print("  Результат может быть неточным. "   # Предупреждаем о возможной неточности
                  "Рекомендуется использовать видео на русском или английском языке.")

    @staticmethod
    def _create_result(result: Dict[str, Any]) -> TranscriptionResult:
        """Создает объект TranscriptionResult из результата Whisper"""
        duration: float = result["segments"][-1]["end"] if result["segments"] else 0  # Получаем длительность из последнего сегмента

        return TranscriptionResult(                     # Создаем объект результата
            text=result["text"],                        # Полный текст транскрипции
            segments=result["segments"],                # Список сегментов с временными метками
            language=result.get("language", "unknown"), # Определенный язык
            duration=duration                           # Длительность аудио
        )


# Можно легко добавить другие транскрибаторы:
# class GoogleSpeechTranscriber(ITranscriber): ...
# class AzureSpeechTranscriber(ITranscriber): ...