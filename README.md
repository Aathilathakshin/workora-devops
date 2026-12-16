
# Workora Notes App

A simple Flask-based Notes Application developed as part of the Workora DevOps internship task.

## Features

- Home page
- About page
- Health check endpoint
- Application version endpoint
- Visit counter
- Create notes
- List all notes
- Get a note by ID
- Delete a note
- Input validation

## Technologies Used

- Python
- Flask
- Pytest
- Git
- GitHub

## Project Structure

```text
notes-app/
├── app.py
├── tests/
│   └── test_app.py
├── requirements.txt
├── pytest.ini
├── .flake8
├── .gitignore
└── README.md
```

## Installation

Create a virtual environment:

```bash
python -m venv .venv
```

Activate the environment on Windows:

```powershell
.venv\Scripts\activate
```

Install dependencies:

```bash
python -m pip install -r requirements.txt
```

## Run the Application

```bash
python app.py
```

Open in browser:

http://127.0.0.1:8000

## Run Tests

```bash
python -m pytest
```

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | / | Home page |
| GET | /about | About page |
| GET | /health | Health status |
| GET | /version | Application version |
| GET | /visits | Visit counter |
| GET | /api/notes | List notes |
| POST | /api/notes | Create note |
| GET | /api/notes/1 | Get note |
| DELETE | /api/notes/1 | Delete note |

## Git Workflow

- Main branch is used for stable code.
- Feature branches are used for development.
- Changes are submitted through Pull Requests.
- Pull Requests are reviewed before merging.
- Merge conflicts are resolved before merging.

## Conflict Resolution

A merge conflict occurred because two feature branches modified the same project status line in README.md.

The conflict was resolved by keeping the final project information and removing all Git conflict markers.

## Project Status

Updated by the Workora development team.

## Author

Workora DevOps Intern
