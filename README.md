![Pipeline Status](https://gitlab.crja72.ru/django/2025/autumn/course/students/351654-Konstantin.zmievskij-course-1474/badges/main/pipeline.svg)

## 1. clone repo

```bash
git clone https://gitlab.crja72.ru/django/2025/autumn/course/students/351654-Konstantin.zmievskij-course-1474.git
cd 351654-Konstantin.zmievskij-course-1474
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
pip3 install -r requirements/prod.txt
```

for developmen
```bash
pip3 install -r requirements/dev.txt
```

for testing
```bash
pip3 install -r requirements/test.txt
```


## 4. environment configuration

create `.env` file by example in `template.env`

```bash
cp template.env lyceum/.env
```


## 5. run server


```bash
python3 manage.py runserver
```

open this url in browser [http://127.0.0.1:8000](http://127.0.0.1:8000)
