# Django Task Manager

A simple Django practice project for managing projects and tasks. This application demonstrates how to build a small web app with Django models, views, templates, forms, routing, and static files.

## Description

This project was created as a hands-on practice application to understand the fundamentals of Django development. It allows users to create projects, create tasks linked to projects, and view stored data through HTML templates.

The application includes:
- a home page
- an about page
- a project list
- a task list
- a project creation form
- a task creation form

It is designed as a learning project focused on backend and full-stack fundamentals using Django.

## Features

- Create new projects
- Create new tasks linked to existing projects
- Display all projects stored in the database
- Display all tasks stored in the database
- Show task status as completed or not completed
- Use Django templates to render HTML pages
- Use static files such as CSS and images
- Use Django ORM to manage database records
- Return JSON responses after form submissions

## Tech Stack

- Python 3.13
- Django 6
- Poetry
- SQLite3
- HTML
- CSS

## Project Structure

```text
.
│   manage.py
│   pyproject.toml
│   poetry.lock
│   README.md
│
├── myapp
│   ├── migrations
│   ├── static
│   │   ├── emi.png
│   │   └── styles
│   │       └── main.css
│   ├── templates
│   │   ├── about.html
│   │   ├── base.html
│   │   ├── create_project.html
│   │   ├── create_task.html
│   │   ├── index.html
│   │   ├── projects.html
│   │   └── task.html
│   ├── admin.py
│   ├── apps.py
│   ├── models.py
│   ├── tests.py
│   ├── urls.py
│   └── views.py
│
└── mysite
    ├── settings.py
    ├── urls.py
    ├── asgi.py
    └── wsgi.py