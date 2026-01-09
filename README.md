## Django Chaiheadq Tweet App

A simple **Tweet Application** built using **Django**, allowing users to authenticate, post tweets, and view them through basic templates. This project was created as part of the **Learning of Basic Django Concepts**.

---

## Features

- User authentication (Register & Login)
- Create and view tweets
- Template-based UI
- Simple tweet posting flow
- Clean project structure

---

## Project Structure

```bash
Django-Chaiheadq-Tweet/
├── chaiheadq/ # Main Django project configuration
│ ├── init.py
│ ├── settings.py # Django settings
│ ├── urls.py # URL declarations
│ └── wsgi.py # WSGI entry point
├── tweet/ # Tweet app
│ ├── migrations/ # DB migrations
│ ├── models.py # Tweet and related models
│ ├── views.py # Views for handling tweet logic
│ ├── urls.py # URLs for tweet features
│ └── templates/ # HTML templates for tweets
├── templates/ # Project‑wide templates
├── manage.py # Django CLI entrypoint
├── requirements.txt # Python dependencies
└── .gitignore
```

## Tech Stack

- **Backend:** Django(Python)
- **Frontend:** Django Templates (HTML, Bootstrap)
- **Database:** SQLite(default)
- **Auth:** Django built-in authentication

---

## Getting Started

Follow these steps to run the project on your machine:

### 1. Clone the repository

```bash
git clone https://github.com/Vishwa-Bhalodiya/Django-Chaiheadq-Tweet.git
cd Django-Chaiheadq-Tweet
```

### 2. Create & Activate Virtual Environment

#### Windows(PowerShell)

```bash
python -m venv venv
venv\Scripts\activate
```

#### macOS / Linux

```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Apply Migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

### 5. Create Superuser (Admin)

```bash
python manage.py runserver
```
