# My Django course project
my yandex lyceum Django specialization project

![Pipeline Status](https://gitlab.crja72.ru/django/2025/autumn/course/students/351654-Konstantin.zmievskij-course-1474/badges/main/pipeline.svg)

## data base ER diogram

![data base ER diogram](ER.jpg)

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
