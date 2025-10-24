# My Django shop app

![Pipeline Status](https://gitlab.crja72.ru/django/2025/autumn/course/students/351654-Konstantin.zmievskij-course-1474/badges/main/pipeline.svg?key_text=lint_and_test&key_width=130)


This project is an online store built with Django, currently under development. It includes a database with models that represent products, categories, and tags. The data in the database can be managed and edited through Django’s admin panel, allowing easy updates to product details and other key information.


# Prerequisites

- Python 3.13 or higher (see [Python version compatibility](https://docs.djangoproject.com/en/dev/faq/install/#what-python-version-can-i-use-with-django))
- Django 5.2
- Virtual environment tool (e.g., `virtualenv` or built-in `venv`)
- Pip package manager
- GNU gettext
- git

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

Linux/macOS
```bash
python3 -m venv venv 

```

Windows
```bash
python -m venv venv 

```

mac/linux activation
```bash
source venv/bin/activate 
```

Windows activation
```bash
.\venv\Scripts\activate 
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

## 6. db configuration

### migrations 
to make a migration run commands

```bash
python manage.py migrate
```

### fixtures

to make fixtures from your DB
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

to load example data base

```bash
python manage.py loaddata fixtures/data.json
```

### project data base structure
![data base ER diogram](ER.jpg)

## 7. creation of super user

```bash
python manage.py createsuperuser
```

## 7. run server


```bash
python manage.py runserver
```

open this url in browser [http://127.0.0.1:8000](http://127.0.0.1:8000)


# Styles

if you want the pages to look right download [bootstrap](https://getbootstrap.com/docs/5.3/getting-started/download/) and put it in /static

## Localization

before next steps you must make sure that you have installed GNU gettext

you can download it for windows [here](https://mlocati.github.io/articles/gettext-iconv-windows.html)

for mac/linux you can get it by yor package manager


## Compile translations for use with:

```bash

python django-admin compilemessages

```

Restart the server after compiling translations.

## To create or update translations, run:


for specific language

```bash

python django-admin makemessage -l <language_code>

```

for all languages from settings

```bash

python django-admin makemessages -a

```

Then edit the translation files located in the `locale/` directory.


