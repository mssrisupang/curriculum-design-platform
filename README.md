# Academic Curriculum Design Platform

A professional MVP for curriculum management, version tracking, and accreditation mapping. 

This project is a high-fidelity starting point for academic idea design, featuring a modular architecture and premium SaaS aesthetics.

## 🌟 Acknowledgments & Credits
This project was initiated as part of the workshop **"Vibe Coding - Idea to Execution"** organized by **GeeksforGeeks** and **Google**. It represents a modern approach to rapid full-stack development using agentic AI.

## 🏛️ 5 Core Pillars
1. **Visualize Progress (Dashboard)**: High-level overview of curriculum status.
2. **Design Studio**: Modular workspace for syllabus construction.
3. **Monitor & Track**: Robust version control and QA audit trail.
4. **Reference Standards**: Mapping to international standards (ABET/AUN-QA).
5. **Brainstorm & Collaborate**: Team discussion board and feedback system.

## 📂 Project Structure
- `backend/`: Flask application factory, SQLAlchemy models, and Blueprint routes.
- `frontend/`: Isolated Jinja2 templates and Vanilla CSS static assets.
- `run.py`: Entry point for local development.
- `Dockerfile`: Container configuration for Google Cloud Run.

## 🚀 Deployment Ready
This project is containerized and optimized for **Google Cloud Run**.

### Local Setup
```bash
pip install -r requirements.txt
python run.py
```

### Cloud Deployment
```bash
gcloud run deploy --source .
```
