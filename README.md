![Pipeline Status](https://gitlab.crja72.ru/django/2025/autumn/course/students/351654-Konstantin.zmievskij-course-1474/badges/main/pipeline.svg)

## 1. Клонирование репозитория

Склонируйте репозиторий проекта на локальный компьютер:

```bash
git clone https://gitlab.crja72.ru/django/2025/autumn/course/students/351654-Konstantin.zmievskij-course-1474.git
cd 351654-Konstantin.zmievskij-course-1474.git
```

## 2. Создание виртуального окружения


```bash
python -m venv venv

source venv/bin/activate  # Linux/macOS

venv\Scripts\activate  # Windows
```

## 3. Установка зависимостей

Установите необходимые пакеты, перечисленные в файлах (выберите в зависимости от нужд) `requirements/dev.txt|prod.txt|test.txt`:

```bash
pip install -r requirements/dev.txt|prod.txt|test.txt
```


## 4. Настройка окружения

проект использует переменные окружения, создайте файл `.env`

Пример `.env` файла в `template.env`


## 5. Запуск сервера разработки

Запустите сервер разработки:

```bash
python manage.py runserver
```

Откройте браузер и перейдите по адресу [http://127.0.0.1:8000](http://127.0.0.1:8000) для просмотра проекта.
