# Основы Python - Справочник для понимания кода

Этот файл поможет вам разобраться в основных концепциях Python, используемых в скрипте.

---

## 📚 Содержание

### Основы Python
1. [Переменные и типы данных](#переменные-и-типы-данных)
2. [Структуры данных](#структуры-данных)
3. [Условия (if/elif/else)](#условия-ifelifelse)
4. [Циклы (for)](#циклы-for)
5. [Функции (def)](#функции-def)
6. [Импорты (import)](#импорты-import)
7. [F-строки (форматирование)](#f-строки-форматирование)
8. [Обработка ошибок (try/except)](#обработка-ошибок-tryexcept)
9. [Работа с файлами (with open)](#работа-с-файлами-with-open)
10. [Операторы](#операторы)

### ООП и паттерны (для main.py)
11. [Классы и объекты](#классы-и-объекты)
12. [Наследование](#наследование)
13. [Интерфейсы и ABC](#интерфейсы-и-abc)
14. [Dataclass](#dataclass)
15. [Type Hints](#type-hints)
16. [Паттерны проектирования](#паттерны-проектирования)

---

## Переменные и типы данных

### Что такое переменная?
Переменная - это "коробка" с именем, в которой хранится значение.

```python
# Создание переменной
name = "YouTube"                    # Строка (str) - текст
age = 25                            # Число целое (int)
price = 19.99                       # Число с плавающей точкой (float)
is_active = True                    # Булево значение (bool) - True или False
nothing = None                      # Пустое значение (NoneType)
```

### Константы
В Python константы пишутся БОЛЬШИМИ БУКВАМИ (это соглашение, не правило):

```python
DEFAULT_VIDEO_URL = "https://youtu.be/..."   # Константа - значение не меняется
```

---

## Структуры данных

### Список (List)
Упорядоченная коллекция элементов в квадратных скобках `[]`:

```python
languages = ["ru", "en", "fr"]      # Список строк
numbers = [1, 2, 3, 4, 5]           # Список чисел

# Доступ к элементам (индексация начинается с 0)
first = languages[0]                # "ru" (первый элемент)
last = languages[-1]                # "fr" (последний элемент)

# Проверка принадлежности
if "ru" in languages:               # Проверяем, есть ли "ru" в списке
    print("Русский поддерживается")
```

### Словарь (Dictionary)
Коллекция пар "ключ: значение" в фигурных скобках `{}`:

```python
person = {
    "name": "Иван",                 # Ключ "name", значение "Иван"
    "age": 30,                      # Ключ "age", значение 30
    "city": "Москва"                # Ключ "city", значение "Москва"
}

# Доступ к значениям
name = person["name"]               # "Иван"
age = person.get("age", 0)          # 30 (если нет ключа, вернет 0)

# Добавление нового ключа
person["email"] = "ivan@mail.ru"    # Добавляем новую пару ключ-значение
```

### Кортеж (Tuple)
Неизменяемый список в круглых скобках `()`:

```python
coordinates = (10, 20, 30)          # Кортеж из 3 чисел

# Распаковка кортежа
x, y, z = coordinates               # x=10, y=20, z=30
```

---

## Условия (if/elif/else)

Условные конструкции позволяют выполнять код в зависимости от условий:

```python
age = 18

if age < 18:                        # Если возраст меньше 18
    print("Несовершеннолетний")
elif age == 18:                     # Иначе если возраст равен 18
    print("Ровно 18 лет")
else:                               # Иначе (во всех остальных случаях)
    print("Совершеннолетний")
```

### Тернарный оператор
Сокращенная форма if/else в одну строку:

```python
# Обычная форма
if age >= 18:
    status = "взрослый"
else:
    status = "ребенок"

# Тернарный оператор (то же самое в одну строку)
status = "взрослый" if age >= 18 else "ребенок"
```

---

## Циклы (for)

Цикл `for` перебирает элементы коллекции:

```python
# Перебор списка
languages = ["ru", "en", "fr"]
for lang in languages:              # Для каждого языка в списке
    print(lang)                     # Выводим язык

# Перебор с индексом
for i, lang in enumerate(languages):  # enumerate дает индекс и элемент
    print(f"{i}: {lang}")           # 0: ru, 1: en, 2: fr

# Перебор словаря
person = {"name": "Иван", "age": 30}
for key, value in person.items():   # Перебираем пары ключ-значение
    print(f"{key} = {value}")       # name = Иван, age = 30
```

---

## Функции (def)

Функция - это блок кода с именем, который можно вызывать многократно:

```python
# Определение функции
def greet(name):                    # def - ключевое слово, name - параметр
    """Приветствует человека"""    # Docstring - документация функции
    message = f"Привет, {name}!"   # Формируем сообщение
    return message                  # Возвращаем результат

# Вызов функции
result = greet("Иван")              # result = "Привет, Иван!"
```

### Параметры со значениями по умолчанию

```python
def power(base, exponent=2):        # exponent=2 - значение по умолчанию
    return base ** exponent         # ** - возведение в степень

power(5)                            # 25 (5 в степени 2)
power(5, 3)                         # 125 (5 в степени 3)
```

### Именованные аргументы

```python
def create_user(name, age, city):
    return f"{name}, {age} лет, {city}"

# Позиционные аргументы (по порядку)
create_user("Иван", 30, "Москва")

# Именованные аргументы (порядок не важен)
create_user(city="Москва", name="Иван", age=30)
```

---

## Импорты (import)

Импорты позволяют использовать код из других модулей:

```python
import os                           # Импортируем весь модуль os
import sys                          # Импортируем весь модуль sys

# Использование
os.remove("file.txt")               # Вызываем функцию из модуля os

# Импорт конкретной функции
from os.path import exists          # Импортируем только функцию exists

# Использование
if exists("file.txt"):              # Можем вызвать напрямую без os.path
    print("Файл существует")
```

---

## F-строки (форматирование)

F-строки позволяют вставлять переменные в текст:

```python
name = "Иван"
age = 30

# Старый способ
message = "Меня зовут " + name + ", мне " + str(age) + " лет"

# F-строка (современный способ)
message = f"Меня зовут {name}, мне {age} лет"

# Форматирование чисел
pi = 3.14159
print(f"Число Пи: {pi:.2f}")        # 3.14 (2 знака после запятой)
```

---

## Обработка ошибок (try/except)

Блок `try/except` позволяет обрабатывать ошибки:

```python
try:
    # Пытаемся выполнить код, который может вызвать ошибку
    number = int("abc")             # Попытка преобразовать "abc" в число

except ValueError as e:             # Если произошла ошибка ValueError
    print(f"Ошибка: {e}")           # Выводим сообщение об ошибке

except Exception as e:              # Ловим любую другую ошибку
    print(f"Неожиданная ошибка: {e}")

finally:                            # Выполняется всегда (даже если была ошибка)
    print("Завершение")
```

---

## Работа с файлами (with open)

Конструкция `with open` безопасно работает с файлами:

```python
# Запись в файл
with open("output.txt", "w", encoding="utf-8") as f:
    f.write("Привет, мир!")         # Записываем текст
    f.write("Вторая строка")        # Записываем еще текст
# Файл автоматически закрывается после выхода из блока with

# Чтение из файла
with open("input.txt", "r", encoding="utf-8") as f:
    content = f.read()              # Читаем весь файл
    print(content)                  # Выводим содержимое

# Режимы открытия файла:
# "r" - read (чтение)
# "w" - write (запись, удаляет старое содержимое)
# "a" - append (добавление в конец файла)
# "r+" - чтение и запись
```

---

## Операторы

### Операторы сравнения

```python
x = 10
y = 20

x == y      # False (равно)
x != y      # True (не равно)
x < y       # True (меньше)
x > y       # False (больше)
x <= y      # True (меньше или равно)
x >= y      # False (больше или равно)
```

### Логические операторы

```python
age = 25
has_license = True

# and - логическое И (оба условия должны быть True)
if age >= 18 and has_license:
    print("Может водить")

# or - логическое ИЛИ (хотя бы одно условие True)
if age < 18 or not has_license:
    print("Не может водить")

# not - логическое НЕ (инверсия)
if not has_license:
    print("Нет прав")
```

### Оператор in

```python
languages = ["ru", "en", "fr"]

# Проверка принадлежности
if "ru" in languages:               # Проверяем, есть ли элемент в списке
    print("Русский поддерживается")

if "de" not in languages:           # Проверяем, что элемента НЕТ в списке
    print("Немецкий не поддерживается")
```

### Арифметические операторы

```python
a = 10
b = 3

a + b       # 13 (сложение)
a - b       # 7 (вычитание)
a * b       # 30 (умножение)
a / b       # 3.333... (деление)
a // b      # 3 (целочисленное деление)
a % b       # 1 (остаток от деления)
a ** b      # 1000 (возведение в степень)
```

### Оператор распаковки (**)

```python
# Распаковка словаря
common_settings = {"quiet": False, "format": "best"}
video_settings = {**common_settings, "output": "video.mp4"}
# video_settings = {"quiet": False, "format": "best", "output": "video.mp4"}

# Распаковка при вызове функции
options = {"language": "ru", "task": "transcribe"}
model.transcribe(audio_file, **options)
# Эквивалентно: model.transcribe(audio_file, language="ru", task="transcribe")
```

---

## Специальные конструкции

### if __name__ == "__main__"

Эта конструкция проверяет, запущен ли скрипт напрямую:

```python
# Если скрипт запущен напрямую (python script.py)
if __name__ == "__main__":
    main()  # Вызываем главную функцию

# Если скрипт импортирован (import script)
# То блок if не выполнится
```

### None

`None` - специальное значение, означающее "ничего" или "отсутствие значения":

```python
result = None                       # Переменная пустая

if result is None:                  # Проверяем на None (используем is, не ==)
    print("Результата нет")

if result:                          # None считается False
    print("Есть результат")
else:
    print("Результата нет")
```

---

## Методы строк

```python
text = "Hello World"

text.lower()        # "hello world" (в нижний регистр)
text.upper()        # "HELLO WORLD" (в верхний регистр)
text.split()        # ["Hello", "World"] (разбить по пробелам)
text.strip()        # Убирает пробелы по краям
text.replace("o", "0")  # "Hell0 W0rld" (заменить символы)

# Проверки
text.startswith("Hello")    # True (начинается с)
text.endswith("World")      # True (заканчивается на)
"Hello" in text             # True (содержит подстроку)
```

---

## Полезные встроенные функции

```python
# len() - длина коллекции
len([1, 2, 3])              # 3 (количество элементов)
len("Hello")                # 5 (количество символов)

# type() - тип объекта
type(42)                    # <class 'int'>
type("text")                # <class 'str'>

# print() - вывод на экран
print("Hello")              # Выводит текст
print(f"Age: {age}")        # Выводит с форматированием

# input() - ввод от пользователя
name = input("Введите имя: ")   # Ждет ввода пользователя

# range() - последовательность чисел
for i in range(5):          # 0, 1, 2, 3, 4
    print(i)

# enumerate() - перебор с индексом
for i, item in enumerate(["a", "b", "c"]):
    print(f"{i}: {item}")   # 0: a, 1: b, 2: c
```

---

## Примеры из скрипта

### Пример 1: Словарь с настройками

```python
common_opts = {
    'quiet': False,                 # Ключ 'quiet' со значением False
    'format': 'best',               # Ключ 'format' со значением 'best'
}
```

### Пример 2: F-строка

```python
youtube_url = "https://youtu.be/..."
print(f"Скачивание из: {youtube_url}")
# Выведет: Скачивание из: https://youtu.be/...
```

### Пример 3: Условие с тернарным оператором

```python
language = None
lang_name = "автоопределение" if language is None else "русском"
# Если language равен None, то lang_name = "автоопределение"
# Иначе lang_name = "русском"
```

### Пример 4: Цикл for со словарем

```python
result = {
    "segments": [
        {"start": 0.0, "end": 5.5, "text": "Привет"},
        {"start": 5.5, "end": 10.0, "text": "Мир"}
    ]
}

for segment in result["segments"]:  # Перебираем список сегментов
    start_time = segment["start"]   # Получаем время начала
    text = segment["text"]          # Получаем текст
    print(f"[{start_time}] {text}")
```

### Пример 5: Обработка ошибок

```python
try:
    with yt_dlp.YoutubeDL(options) as ydl:
        info = ydl.extract_info(url, download=True)
except Exception as e:
    print(f"Ошибка: {e}")
    sys.exit(1)
```

---

## 📚 Дополнительные ресурсы

- [Официальная документация Python (RU)](https://docs.python.org/ru/3/)
- [Learn Python](https://www.learnpython.org/ru/)
- [Python Tutorial](https://pythonworld.ru/samouchitel-python)

---

## Классы и объекты

### Что такое класс?
Класс - это "чертеж" или "шаблон" для создания объектов. Объект - это конкретный экземпляр класса.

```python
# Определение класса
class Dog:
    """Класс, представляющий собаку"""

    def __init__(self, name, age):          # Конструктор - вызывается при создании объекта
        self.name = name                    # self - ссылка на текущий объект
        self.age = age                      # Атрибут объекта

    def bark(self):                         # Метод класса
        return f"{self.name} говорит: Гав!"

    def get_age_in_human_years(self):       # Метод с вычислениями
        return self.age * 7

# Создание объектов (экземпляров класса)
my_dog = Dog("Шарик", 3)                    # my_dog - объект класса Dog
another_dog = Dog("Бобик", 5)               # another_dog - другой объект

# Использование методов и атрибутов
print(my_dog.name)                          # "Шарик" (доступ к атрибуту)
print(my_dog.bark())                        # "Шарик говорит: Гав!" (вызов метода)
print(my_dog.get_age_in_human_years())      # 21
```

### Атрибуты класса vs атрибуты экземпляра

```python
class Counter:
    total_count = 0                         # Атрибут класса (общий для всех объектов)

    def __init__(self, name):
        self.name = name                    # Атрибут экземпляра (уникальный для объекта)
        Counter.total_count += 1            # Увеличиваем счетчик класса

counter1 = Counter("Первый")
counter2 = Counter("Второй")

print(Counter.total_count)                  # 2 (общий счетчик)
print(counter1.name)                        # "Первый" (уникальный атрибут)
print(counter2.name)                        # "Второй" (уникальный атрибут)
```

### Пример из проекта

```python
# Из файла models.py
class VideoInfo:
    """Класс для хранения информации о видео"""

    def __init__(self, url, title, duration=None):
        self.url = url                      # URL видео
        self.title = title                  # Название видео
        self.duration = duration            # Длительность (опционально)

# Использование
video = VideoInfo(
    url="https://youtu.be/...",
    title="Урок Python"
)
print(video.title)                          # "Урок Python"
```

---

## Наследование

Наследование позволяет создавать новые классы на основе существующих, расширяя их функциональность.

```python
# Базовый класс (родитель)
class Animal:
    """Базовый класс для всех животных"""

    def __init__(self, name):
        self.name = name

    def speak(self):
        return "Животное издает звук"

    def sleep(self):
        return f"{self.name} спит"

# Производный класс (наследник)
class Dog(Animal):                          # Dog наследуется от Animal
    """Класс собаки, наследующий Animal"""

    def speak(self):                        # Переопределяем метод родителя
        return f"{self.name} говорит: Гав!"

    def fetch(self):                        # Добавляем новый метод
        return f"{self.name} приносит мяч"

class Cat(Animal):                          # Cat тоже наследуется от Animal
    """Класс кошки, наследующий Animal"""

    def speak(self):                        # Переопределяем метод
        return f"{self.name} говорит: Мяу!"

    def climb(self):                        # Добавляем новый метод
        return f"{self.name} лазит по дереву"

# Использование
dog = Dog("Шарик")
cat = Cat("Мурка")

print(dog.speak())                          # "Шарик говорит: Гав!"
print(cat.speak())                          # "Мурка говорит: Мяу!"
print(dog.sleep())                          # "Шарик спит" (метод из Animal)
print(cat.sleep())                          # "Мурка спит" (метод из Animal)
print(dog.fetch())                          # "Шарик приносит мяч" (только у Dog)
print(cat.climb())                          # "Мурка лазит по дереву" (только у Cat)
```

### Вызов методов родительского класса

```python
class Employee:
    """Базовый класс работника"""

    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def get_info(self):
        return f"Работник: {self.name}, Зарплата: {self.salary}"

class Manager(Employee):
    """Менеджер с бонусом"""

    def __init__(self, name, salary, bonus):
        super().__init__(name, salary)      # Вызываем конструктор родителя
        self.bonus = bonus

    def get_info(self):
        base_info = super().get_info()      # Получаем инфо от родителя
        return f"{base_info}, Бонус: {self.bonus}"

manager = Manager("Иван", 100000, 20000)
print(manager.get_info())
# "Работник: Иван, Зарплата: 100000, Бонус: 20000"
```

---

## Интерфейсы и ABC

ABC (Abstract Base Class) - абстрактный базовый класс, который определяет интерфейс.

```python
from abc import ABC, abstractmethod         # Импортируем ABC и декоратор

# Определение интерфейса
class IDownloader(ABC):
    """Интерфейс для загрузчиков видео"""

    @abstractmethod                         # Абстрактный метод (должен быть реализован)
    def download(self, url: str) -> str:
        """Скачивает видео и возвращает путь к файлу"""
        pass                                # Реализация не нужна в интерфейсе

# Реализация интерфейса
class YouTubeDownloader(IDownloader):
    """Загрузчик для YouTube"""

    def download(self, url: str) -> str:    # Реализуем абстрактный метод
        print(f"Скачиваю с YouTube: {url}")
        # Код скачивания...
        return "video.mp4"

class VimeoDownloader(IDownloader):
    """Загрузчик для Vimeo"""

    def download(self, url: str) -> str:    # Реализуем абстрактный метод
        print(f"Скачиваю с Vimeo: {url}")
        # Код скачивания...
        return "vimeo_video.mp4"

# Использование
def process_video(downloader: IDownloader, url: str):
    """Функция принимает любой объект с интерфейсом IDownloader"""
    file_path = downloader.download(url)    # Вызываем метод интерфейса
    print(f"Видео сохранено: {file_path}")

# Можем использовать любую реализацию
youtube = YouTubeDownloader()
vimeo = VimeoDownloader()

process_video(youtube, "https://youtu.be/...")  # Работает с YouTube
process_video(vimeo, "https://vimeo.com/...")   # Работает с Vimeo
```

### Зачем нужны интерфейсы?

```python
# ❌ БЕЗ интерфейса - жесткая зависимость
class VideoProcessor:
    def __init__(self):
        self.downloader = YouTubeDownloader()  # Жестко привязаны к YouTube

    def process(self, url):
        # Если нужен Vimeo - придется менять код класса
        return self.downloader.download(url)

# ✅ С интерфейсом - гибкость
class VideoProcessor:
    def __init__(self, downloader: IDownloader):  # Принимаем интерфейс
        self.downloader = downloader              # Не важно какая реализация

    def process(self, url):
        return self.downloader.download(url)      # Работает с любым downloader

# Можем легко менять реализацию
processor1 = VideoProcessor(YouTubeDownloader())  # Используем YouTube
processor2 = VideoProcessor(VimeoDownloader())    # Используем Vimeo
```

---

## Dataclass

`@dataclass` - декоратор, который автоматически создает методы `__init__`, `__repr__`, `__eq__` и другие.

### Без @dataclass

```python
# Обычный класс - много boilerplate кода
class VideoInfo:
    def __init__(self, url, title, duration=None):
        self.url = url
        self.title = title
        self.duration = duration

    def __repr__(self):
        return f"VideoInfo(url={self.url}, title={self.title}, duration={self.duration})"

    def __eq__(self, other):
        if not isinstance(other, VideoInfo):
            return False
        return self.url == other.url and self.title == other.title and self.duration == other.duration
```

### С @dataclass

```python
from dataclasses import dataclass
from typing import Optional

# То же самое, но намного короче!
@dataclass
class VideoInfo:
    """Информация о видео"""
    url: str                                # Обязательное поле
    title: str                              # Обязательное поле
    duration: Optional[float] = None        # Опциональное поле со значением по умолчанию

# Использование
video1 = VideoInfo(
    url="https://youtu.be/...",
    title="Урок Python"
)

video2 = VideoInfo(
    url="https://youtu.be/...",
    title="Урок Python",
    duration=120.5
)

print(video1)                               # VideoInfo(url='...', title='Урок Python', duration=None)
print(video1 == video2)                     # False (duration разный)
```

### Примеры из проекта

```python
# Из файла models.py
@dataclass
class TranscriptionResult:
    """Результат транскрибации"""
    text: str                               # Полный текст
    segments: list                          # Сегменты с таймингами
    language: str                           # Определенный язык
    duration: float                         # Длительность аудио

    def get_word_count(self) -> int:        # Можно добавлять методы
        """Подсчитывает количество слов"""
        return len(self.text.split())

# Использование
result = TranscriptionResult(
    text="Привет мир",
    segments=[{"start": 0.0, "end": 1.5, "text": "Привет мир"}],
    language="ru",
    duration=1.5
)
print(result.get_word_count())              # 2
```

---

## Type Hints

Type hints (аннотации типов) - подсказки типов для переменных, параметров и возвращаемых значений. Они помогают:
- Понять, какие типы данных ожидает/возвращает функция
- Обнаружить ошибки до запуска программы (с помощью линтеров)
- Улучшить автодополнение в IDE
- Сделать код более читаемым и понятным

### Простые типы

```python
from typing import List, Dict, Optional, Tuple, Union, Any

# Простые типы
def greet(name: str) -> str:                # name - строка, возвращает строку
    return f"Привет, {name}!"

age: int = 25                               # age - целое число
price: float = 19.99                        # price - число с плавающей точкой
is_active: bool = True                      # is_active - булево значение
config: Dict[str, Any] = {}                 # config - словарь с любыми значениями

# List (список)
numbers: List[int] = [1, 2, 3, 4, 5]        # Список целых чисел
names: List[str] = ["Иван", "Мария"]        # Список строк

# Dict (словарь)
person: Dict[str, int] = {                  # Ключи - str, значения - int
    "age": 30,
    "height": 180
}

settings: Dict[str, Any] = {                # Any - любой тип значения
    "quiet": False,
    "format": "best",
    "timeout": 30
}

# Optional (может быть None)
def find_user(id: int) -> Optional[str]:    # Возвращает str или None
    if id == 1:
        return "Иван"
    return None

video_file: Optional[str] = None            # Может быть строка или None
audio_file: Optional[str] = "audio.mp3"     # Может быть строка или None

# Tuple (кортеж)
coordinates: Tuple[int, int] = (10, 20)     # Кортеж из двух int
result: Tuple[str, Optional[str], VideoInfo]  # Кортеж из разных типов

# Union (несколько типов)
def process(value: Union[int, str]) -> str: # value может быть int или str
    return str(value)

# Для функций
def download_video(
    url: str,                               # url - строка
    quality: str = "best",                  # quality - строка со значением по умолчанию
    timeout: Optional[int] = None           # timeout - int или None
) -> Dict[str, str]:                        # Возвращает словарь str -> str
    return {
        "url": url,
        "status": "downloaded"
    }
```

### Аннотации для атрибутов класса

```python
class Statistics Observer:
    """Наблюдатель для сбора статистики"""

    def __init__(self) -> None:
        # Аннотируем атрибуты экземпляра
        self.total_videos: int = 0              # Общее количество видео
        self.processed_videos: int = 0          # Успешно обработанных
        self.failed_videos: int = 0             # Количество ошибок
        self.total_duration: float = 0.0        # Общая длительность
        self.total_words: int = 0               # Общее количество слов

# С аннотациями сразу понятно, какие типы у атрибутов!
```

### Аннотации для переменных в функциях

```python
def process_single_video(url: str, index: int, total: int) -> ProcessingResult:
    """Обрабатывает одно видео"""

    # Аннотируем локальные переменные
    audio_file: str                             # Путь к аудио
    video_file: Optional[str]                   # Путь к видео (может отсутствовать)
    video_info: VideoInfo                       # Информация о видео

    audio_file, video_file, video_info = download_video(url)

    output_folder: str = create_folder(video_info.title)
    transcription: TranscriptionResult = transcribe(audio_file)

    return ProcessingResult(...)
```

### Примеры из проекта

```python
# Из файла interfaces.py
from abc import ABC, abstractmethod
from typing import Optional, List

class ITranscriber(ABC):
    """Интерфейс транскрибатора"""

    @abstractmethod
    def transcribe(
        self,
        audio_file: str,                    # Путь к аудио (строка)
        language: Optional[str] = None      # Язык или None
    ) -> TranscriptionResult:               # Возвращает TranscriptionResult
        pass

class IProgressObserver(ABC):
    """Интерфейс наблюдателя прогресса"""

    @abstractmethod
    def on_start(self, total_videos: int) -> None:  # Принимает int, ничего не возвращает
        pass

    @abstractmethod
    def on_error(self, error: Exception, context: str) -> None:
        pass
```

---

## Паттерны проектирования

Паттерны проектирования - проверенные решения типичных проблем программирования.

### 1. Strategy (Стратегия)

Позволяет выбирать алгоритм во время выполнения программы.

```python
# Проблема: нужно поддерживать разные способы скачивания видео

# Решение: Strategy pattern
from abc import ABC, abstractmethod

# 1. Определяем интерфейс стратегии
class IDownloader(ABC):
    @abstractmethod
    def download(self, url: str) -> str:
        pass

# 2. Реализуем разные стратегии
class YouTubeDownloader(IDownloader):
    def download(self, url: str) -> str:
        print(f"Скачиваю с YouTube: {url}")
        return "youtube_video.mp4"

class VimeoDownloader(IDownloader):
    def download(self, url: str) -> str:
        print(f"Скачиваю с Vimeo: {url}")
        return "vimeo_video.mp4"

# 3. Используем стратегию
class VideoProcessor:
    def __init__(self, downloader: IDownloader):  # Принимаем стратегию
        self.downloader = downloader

    def process(self, url: str):
        file = self.downloader.download(url)      # Используем выбранную стратегию
        print(f"Обработка: {file}")

# Можем легко менять стратегию
processor = VideoProcessor(YouTubeDownloader())
processor.process("https://youtu.be/...")

processor = VideoProcessor(VimeoDownloader())   # Меняем стратегию
processor.process("https://vimeo.com/...")
```

### 2. Observer (Наблюдатель)

Позволяет объектам получать уведомления об изменениях в других объектах.

```python
# Проблема: нужно отслеживать прогресс обработки видео

# Решение: Observer pattern
from abc import ABC, abstractmethod
from typing import List

# 1. Определяем интерфейс наблюдателя
class IProgressObserver(ABC):
    @abstractmethod
    def on_start(self, total: int) -> None:
        pass

    @abstractmethod
    def on_complete(self, index: int) -> None:
        pass

# 2. Реализуем наблюдателей
class ConsoleObserver(IProgressObserver):
    def on_start(self, total: int) -> None:
        print(f"Начинаю обработку {total} видео")

    def on_complete(self, index: int) -> None:
        print(f"Видео {index} обработано")

class StatisticsObserver(IProgressObserver):
    def __init__(self):
        self.processed = 0

    def on_start(self, total: int) -> None:
        self.processed = 0

    def on_complete(self, index: int) -> None:
        self.processed += 1
        print(f"Статистика: {self.processed} обработано")

# 3. Класс, который уведомляет наблюдателей
class VideoProcessor:
    def __init__(self):
        self.observers: List[IProgressObserver] = []

    def add_observer(self, observer: IProgressObserver):
        self.observers.append(observer)

    def _notify_start(self, total: int):
        for observer in self.observers:
            observer.on_start(total)

    def _notify_complete(self, index: int):
        for observer in self.observers:
            observer.on_complete(index)

    def process_videos(self, urls: List[str]):
        self._notify_start(len(urls))           # Уведомляем о начале

        for i, url in enumerate(urls):
            # Обработка видео...
            self._notify_complete(i + 1)        # Уведомляем о завершении

# Использование
processor = VideoProcessor()
processor.add_observer(ConsoleObserver())       # Добавляем наблюдателя
processor.add_observer(StatisticsObserver())    # Добавляем еще одного

processor.process_videos(["url1", "url2"])
# Вывод:
# Начинаю обработку 2 видео
# Статистика: 0 обработано
# Видео 1 обработано
# Статистика: 1 обработано
# Видео 2 обработано
# Статистика: 2 обработано
```

### 3. Facade (Фасад)

Предоставляет простой интерфейс к сложной системе.

```python
# Проблема: сложная система из множества компонентов

# Решение: Facade pattern
class VideoProcessor:
    """Фасад, упрощающий работу с системой"""

    def __init__(self, downloader, transcriber, file_manager):
        self.downloader = downloader        # Сложный компонент 1
        self.transcriber = transcriber      # Сложный компонент 2
        self.file_manager = file_manager    # Сложный компонент 3

    def process_video(self, url: str) -> None:
        """Простой метод, скрывающий сложность"""
        # Внутри координирует работу всех компонентов
        video_info = self.downloader.download(url)
        result = self.transcriber.transcribe(video_info.audio_path)
        self.file_manager.save_transcription(result)

# Использование - просто и понятно
processor = VideoProcessor(downloader, transcriber, file_manager)
processor.process_video("https://youtu.be/...")  # Один вызов вместо трех
```

### 4. Dependency Injection (Внедрение зависимостей)

Передача зависимостей через конструктор, а не создание их внутри класса.

```python
# ❌ БЕЗ Dependency Injection - жесткие зависимости
class VideoProcessor:
    def __init__(self):
        self.downloader = YouTubeDownloader()   # Создаем внутри - плохо
        self.transcriber = WhisperTranscriber() # Трудно тестировать и менять

    def process(self, url):
        # ...
        pass

# ✅ С Dependency Injection - гибкость
class VideoProcessor:
    def __init__(
        self,
        downloader: IDownloader,            # Принимаем через конструктор
        transcriber: ITranscriber           # Можем передать любую реализацию
    ):
        self.downloader = downloader        # Сохраняем зависимость
        self.transcriber = transcriber

    def process(self, url):
        # ...
        pass

# Создаем зависимости снаружи
youtube_downloader = YouTubeDownloader()
whisper_transcriber = WhisperTranscriber()

# Внедряем зависимости
processor = VideoProcessor(
    downloader=youtube_downloader,          # Внедряем через конструктор
    transcriber=whisper_transcriber
)

# Легко менять реализацию
vimeo_processor = VideoProcessor(
    downloader=VimeoDownloader(),           # Другая реализация
    transcriber=whisper_transcriber
)
```

---

## Практический пример: создание нового загрузчика

Допустим, вы хотите добавить поддержку Vimeo в проект:

```python
# 1. Создаем новый файл vimeo_downloader.py
from interfaces import IDownloader
from models import VideoInfo

class VimeoDownloader(IDownloader):
    """Загрузчик для Vimeo"""

    def download(self, url: str, output_path: str) -> VideoInfo:
        """Скачивает видео с Vimeo"""
        # Реализуем интерфейс IDownloader
        print(f"Скачиваю с Vimeo: {url}")

        # Здесь ваш код скачивания с Vimeo...

        return VideoInfo(
            url=url,
            title="Vimeo Video",
            duration=120.0
        )

# 2. Используем в main.py
from vimeo_downloader import VimeoDownloader

# Создаем загрузчик Vimeo вместо YouTube
downloader = VimeoDownloader()  # Вместо YouTubeDownloader()

# Остальной код не меняется благодаря интерфейсу!
processor = VideoProcessor(
    downloader=downloader,      # Используем Vimeo
    transcriber=transcriber,
    file_manager=file_manager,
    config=config
)
```

---

## Сравнение: простая vs ООП версия

### Простая версия (`youtube_to_text_whisper.py`)

```python
# Весь код в одном файле
def download_video(url):
    # Код скачивания
    pass

def transcribe_audio(file):
    # Код транскрибации
    pass

def main():
    download_video(url)
    transcribe_audio(file)

main()
```

**Плюсы:**
- Простота для понимания
- Быстро начать работу
- Мало файлов

**Минусы:**
- Трудно добавлять новые функции
- Трудно тестировать
- Весь код в одном месте

### ООП версия (`main.py` + модули)

```python
# Код разделен по файлам и классам
# main.py
from downloaders import YouTubeDownloader
from transcribers import WhisperTranscriber
from processor import VideoProcessor

downloader = YouTubeDownloader()
transcriber = WhisperTranscriber()
processor = VideoProcessor(downloader, transcriber)

processor.process_videos(urls)
```

**Плюсы:**
- Легко добавлять новые функции (новые классы)
- Легко тестировать (моки, интерфейсы)
- Модульность - каждый компонент отдельно
- Можно переиспользовать код

**Минусы:**
- Больше файлов
- Нужно понимать ООП

---

## Полезные ресурсы

### ООП в Python
- [ООП в Python (официальная документация)](https://docs.python.org/ru/3/tutorial/classes.html)
- [Паттерны проектирования на Python](https://refactoring.guru/ru/design-patterns/python)
- [Real Python - OOP](https://realpython.com/python3-object-oriented-programming/)

### Документация проекта
- [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md) - Подробная архитектура
- [docs/OOP_GUIDE.md](docs/OOP_GUIDE.md) - Руководство по ООП версии
- [docs/EXAMPLES.md](docs/EXAMPLES.md) - Примеры расширений
- [docs/CLASS_DIAGRAM.md](docs/CLASS_DIAGRAM.md) - Диаграммы классов

---

## Практика

### Задание 1: Создайте свой класс
```python
# Создайте класс Book с атрибутами title, author, pages
# Добавьте метод get_info(), который возвращает информацию о книге
```

### Задание 2: Используйте наследование
```python
# Создайте базовый класс Vehicle
# Создайте классы Car и Bike, наследующие Vehicle
# Переопределите метод get_type() в каждом классе
```

### Задание 3: Добавьте новый загрузчик
```python
# Используя интерфейс IDownloader из проекта,
# создайте класс RutubeDownloader для скачивания с Rutube
```

---

**Совет:** Запускайте маленькие фрагменты кода в интерактивном режиме Python (введите `python` в терминале), чтобы экспериментировать и лучше понять, как работает код!