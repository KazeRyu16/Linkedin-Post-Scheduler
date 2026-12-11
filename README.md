# SocialShare

A Django-based social media scheduling backend that allows users to create posts and schedule their publishing to LinkedIn.

Built with Python, Django, PostgreSQL, LinkedIn OAuth, and Inngest for background workflow execution.

## Features

- **Post Management:** Create and manage social media posts.
- **LinkedIn Integration:** Connect LinkedIn using OAuth authentication.
- **LinkedIn Publishing:** Publish posts through the LinkedIn API.
- **Scheduled Publishing:** Schedule posts for future publication.
- **Background Workflows:** Use Inngest to execute scheduled publishing workflows.
- **Post Validation:** Validate post scheduling and publishing conditions.
- **Database:** Store users, posts, and scheduling information using PostgreSQL.
- **Static Files:** Serve collected static files using WhiteNoise.
- **Environment Configuration:** Keep application secrets and database credentials outside the source code.

## Tech Stack

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| Django | Web framework |
| PostgreSQL | Database |
| Django Allauth | Social authentication |
| LinkedIn API | LinkedIn integration and publishing |
| Inngest | Background workflows and scheduling |
| Docker | Local Inngest development environment |
| WhiteNoise | Static file serving |
| Git & GitHub | Version control |

## Architecture

```text
             User
               |
               v
         Django Backend
               |
       +-------+--------+
       |                |
       v                v
   PostgreSQL       Inngest
   Database         Workflows
                        |
                        v
                  Scheduled Task
                        |
                        v
                   LinkedIn API
                        |
                        v
                  LinkedIn Post
```

## Project Structure

```text
SocialShare/
│
├── src/
│   ├── cfehome/
│   │   ├── settings.py
│   │   ├── urls.py
│   │   ├── wsgi.py
│   │   └── asgi.py
│   │
│   ├── posts/
│   │   ├── models.py
│   │   ├── admin.py
│   │   ├── views.py
│   │   └── tests.py
│   │
│   ├── helpers/
│   │   └── linkedin.py
│   │
│   ├── scheduler/
│   │   ├── client.py
│   │   ├── functions.py
│   │   └── views.py
│   │
│   └── manage.py
│
├── notebooks/
├── compose.yaml
├── requirements.txt
├── .env.example
└── README.md
```

## Getting Started

### Prerequisites

- Python 3.12+
- PostgreSQL
- Docker and Docker Compose
- A LinkedIn Developer Application with the required API permissions

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd SocialShare
```

Replace `YOUR_GITHUB_REPOSITORY_URL` with your actual GitHub repository URL.

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate it:

Linux/macOS:

```bash
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Use `.env.example` as a reference and configure these variables in your environment:

```env
SECRET_KEY=your-secret-key
DEBUG=True
ALLOWED_HOSTS=localhost,127.0.0.1,host.docker.internal

DB_NAME=socialshare
DB_USER=socialshare_user
DB_PASSWORD=your-database-password
DB_HOST=localhost
DB_PORT=5432
```

Generate a Django secret key using:

```bash
python -c 'from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())'
```

Set the generated key as `SECRET_KEY`.

**Note:** The project currently reads environment variables directly. Creating a `.env` file alone does not automatically load them.

### 5. Set up PostgreSQL

Create a PostgreSQL database and user matching the environment variables above.

Make sure PostgreSQL is running before starting Django.

### 6. Run database migrations

```bash
python src/manage.py migrate
```

### 7. Create an administrator account

```bash
python src/manage.py createsuperuser
```

### 8. Start Django

```bash
python src/manage.py runserver
```

Access the application at:

http://127.0.0.1:8000/

Django Admin:

http://127.0.0.1:8000/admin/

### 9. Start Inngest locally

In another terminal, activate the virtual environment and navigate to the project root.

Start the Inngest Dev Server:

```bash
docker compose up
```

Open the Inngest dashboard:

http://localhost:8288/

The local Inngest server connects to the Django application through the configured endpoint in `compose.yaml`.

## LinkedIn Integration

SocialShare uses LinkedIn OAuth authentication to connect user accounts and publish posts.

To configure LinkedIn integration:

1. Create an application in the LinkedIn Developer Portal.
2. Configure the appropriate OAuth redirect URL.
3. Add the LinkedIn client credentials through Django Admin.
4. Configure the required OAuth scopes.
5. Connect a LinkedIn account.
6. Test publishing and scheduled workflows.

Never commit OAuth client secrets, access tokens, or database passwords to GitHub.

## Environment Variables

| Variable | Description |
|---|---|
| `SECRET_KEY` | Django secret key |
| `DEBUG` | Enables or disables debug mode |
| `ALLOWED_HOSTS` | Allowed application hostnames |
| `DB_NAME` | PostgreSQL database name |
| `DB_USER` | PostgreSQL username |
| `DB_PASSWORD` | PostgreSQL password |
| `DB_HOST` | Database hostname |
| `DB_PORT` | Database port |

## Current Project Status

- Django backend implemented.
- PostgreSQL integration configured.
- LinkedIn OAuth integration implemented.
- LinkedIn publishing tested locally.
- Inngest scheduling workflows implemented and tested locally.
- Docker-based local Inngest environment configured.
- Production configuration preparation completed.

Production deployment and live-server testing are still pending.

## Future Improvements

- Add support for additional social media platforms.
- Build a frontend for post management.
- Implement automated backend tests.
- Improve production deployment and monitoring.
- Implement CI/CD using GitHub Actions.

---

**Author:** Your Name

**Project:** SocialShare
