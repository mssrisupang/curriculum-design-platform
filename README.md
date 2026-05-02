# Academic Curriculum Design Platform

A professional MVP for curriculum management, version tracking, and accreditation mapping.

## Project Structure
- `backend/`: Contains the Flask application, database models, and routes.
- `frontend/`: Contains the Jinja2 templates and static assets (CSS, JS).
- `run.py`: The entry point to start the development server.
- `Dockerfile`: Production-ready container configuration.

## How to Run Locally
1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
2. Start the server:
   ```bash
   python run.py
   ```

## Deployment
This project is containerized. To deploy using Docker:
```bash
docker build -t curriculum-platform .
docker run -p 5000:5000 curriculum-platform
```
