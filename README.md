# My Django shop app

![Pipeline Status](https://gitlab.crja72.ru/django/2025/autumn/course/students/351654-Konstantin.zmievskij-course-1474/badges/main/pipeline.svg)


This project is an online store built with Django, currently under development. It includes a database with models that represent products, categories, and tags. The data in the database can be managed and edited through Django’s admin panel, allowing easy updates to product details and other key information.


# Prerequisites

- Python 3.13 or higher (see [Python version compatibility](https://docs.djangoproject.com/en/dev/faq/install/#what-python-version-can-i-use-with-django))
- Django 5.2
- Virtual environment tool (e.g., `virtualenv` or built-in `venv`)
- Pip package manager


# how to run project

## 1. clone repo

```bash
git clone https://gitlab.crja72.ru/django/2025/autumn/course/students/351654-Konstantin.zmievskij-course-1474.git
```

Change directory to project

```bash
cd 351654-Konstantin.zmievskij-course-1474
```

## 2. Venv creation


```bash
python3 -m venv venv

```

mac/linux activation
```bash
source venv/bin/activate  # Linux/macOS
```

Windows activation
```bash
.\venv\Scripts\activate  # Windows
```

## 3. install requirements

for production runing
```bash
pip install -r requirements/prod.txt
```

for developmen
```bash
pip install -r requirements/dev.txt
```

for testing
```bash
pip install -r requirements/test.txt
```


## 4. environment configuration

create `.env` file by example in `template.env`

```bash
cp template.env .env
```


## 5. cahnge directory to project 

```bash
cd lyceum
```

## 6. run server


```bash
python manage.py runserver
```

open this url in browser [http://127.0.0.1:8000](http://127.0.0.1:8000)


# Localization
To add new translations to the project, follow these steps:

Extract translation strings and create .po files for the target language(use -l <lang code>) or all languages (-a):

```bash
python manage.py makemessages -a
```
This command scans the project for marked strings and creates or updates translation files in the locale/ directory, e.g., locale/ru/LC_MESSAGES/django.po.

Edit the .po file to add necessary translations.

Compile the .po files into binary .mo files that Django uses:

```bash
python manage.py compilemessages
```
Restart the server to apply translations.


```bash
python manage.py compilemessages
Restart the server to apply translations.
```

# data base

## migrations 
to make a migration run commands

```bash
python manage.py makemigration
```

```bash
python manage.py migrate
```

## fixtures

to make fixtures
```bash
python manage.py dumpdata --indent 2 >> .\fixtures\"your file".json     #linux/mac
```

```bash
python -Xutf8 .\manage.py dumpdata --indent 2 catalog -o .\fixtures\"your file".json      #windows
```

to load data

```bash
python manage.py load fixtures/"your file".json
```

## project data base structure
![data base ER diogram](ER.jpg)
