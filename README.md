# Todo application (CSE3101 Lab Worksheet I)

A database-driven Todo app built with Django and PostgreSQL.

## Setup

1. Install Python 3.14 (Python Install Manager) and PostgreSQL.
2. Create a database and user:

       CREATE ROLE todo_user LOGIN CREATEDB PASSWORD 'your-password';
       CREATE DATABASE todo_db OWNER todo_user;

3. Create a virtual environment and install packages:

       py -V:3.14 -m venv .venv
       .venv\Scripts\activate
       pip install -r requirements.txt

4. Copy `.env.example` to `.env` and fill in your own values.
5. Run:

       python manage.py migrate
       python manage.py runserver

Open http://127.0.0.1:8000/tasks/. Run the tests with `python manage.py test`.

`CREATEDB` is only needed so that the tests can create a temporary database.
