# Python Todo App 📋

A simple Todo web application built with Flask, containerized using Docker Compose.

## Features
- ✅ Add new tasks
- 📋 View all tasks
- 🗑️ Delete tasks
- ☑️ Mark tasks as completed

## Project Structure
```
python-todo-app/
├── app.py               # Flask application
├── requirements.txt     # Python dependencies
├── Dockerfile           # Docker image config
├── docker-compose.yml   # Docker Compose config
└── templates/
    └── index.html       # Frontend UI
```

## Run with Docker Compose

```bash
docker compose up --build
```

Then open: [http://localhost:5000](http://localhost:5000)

## Run Locally (without Docker)

```bash
pip install -r requirements.txt
python app.py
```

## Tech Stack
- **Backend**: Python / Flask
- **Frontend**: HTML, CSS, Jinja2 templates
- **Containerization**: Docker & Docker Compose
