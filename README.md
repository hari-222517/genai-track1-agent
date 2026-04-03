# Smart Text Summarizer Agent - Google Gen AI Track 1

## Overview
The **Smart Text Summarizer Agent** is a single-task AI agent designed to perform high-quality text summarization using Google's Gemini 1.5 Flash model. It is built for the Google Gen AI Track 1 hackathon, focusing on clean architecture, reliability, and ease of deployment.

## Features
- **AI-Powered Summarization**: Uses Gemini 1.5 Flash for intelligent text processing.
- **Multiple Modes**: Supports `short`, `medium`, and `detailed` summary lengths.
- **Robust Reliability**: Features a built-in deterministic extractive fallback summarizer that kicks in if the Gemini API quota is exceeded or fails.
- **Structured Output**: Returns both a summary and key points extracted from the text.
- **Cloud Ready**: Fully containerized and optimized for Google Cloud Run.
- **Self-Documenting**: Interactive API documentation via Swagger UI.

## Tech Stack
- **Python 3.11+**
- **FastAPI** (Web Framework)
- **Gemini 1.5 Flash** (Inference)
- **Docker** (Containerization)
- **Pydantic** (Data Validation)

## Folder Structure
```
genai-track1-agent/
├── app/
│   ├── __init__.py
│   ├── agent.py     # Main Agent Logic & Fallback
│   ├── main.py      # FastAPI Routes
│   └── schemas.py   # Pydantic Models
├── requirements.txt
├── Dockerfile
├── .env.example
├── .gitignore
└── README.md
```

## API Endpoints

### `GET /`
Returns project status and documentation link.

### `GET /health`
Simple health check for monitoring and Cloud Run.

### `POST /summarize`
Summarizes the provided text.

#### Sample Request
```json
{
  "text": "Artificial Intelligence is transforming industries by enabling automation, improving decision-making, and enhancing user experiences. From healthcare to finance, AI systems are helping organizations work faster and more efficiently. However, responsible AI development is important to ensure fairness, transparency, and ethical use.",
  "mode": "medium"
}
```

#### Sample Response
```json
{
  "summary": "Artificial Intelligence is transforming industries through automation, better decision-making, and improved user experiences. It is widely used in sectors like healthcare and finance to improve efficiency. Responsible AI development is also essential to ensure fairness, transparency, and ethical use.",
  "key_points": [
    "AI supports automation and better decisions.",
    "Healthcare and finance are major AI use cases.",
    "Responsible AI development is important."
  ],
  "mode": "medium"
}
```

## Local Setup

1. **Clone the repository**
2. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```
3. **Configure Environment**:
   Create a `.env` file and add your Gemini API Key:
   ```
   GOOGLE_API_KEY=your_actual_api_key_here
   ```
4. **Run the App**:
   ```bash
   python -m uvicorn app.main:app --reload
   ```
5. **Access Documentation**:
   Open `http://localhost:8000/docs` in your browser.

## Cloud Run Deployment

1. **Build and Submit to Artifact Registry**:
   ```bash
   gcloud builds submit --tag gcr.io/YOUR_PROJECT_ID/summarizer-agent
   ```
2. **Deploy to Cloud Run**:
   ```bash
   gcloud run deploy summarizer-agent \
     --image gcr.io/YOUR_PROJECT_ID/summarizer-agent \
     --platform managed \
     --region YOUR_REGION \
     --set-env-vars GOOGLE_API_KEY=your_actual_api_key_here \
     --allow-unauthenticated
   ```

## Hackathon Submission Notes
This project prioritizes **reliability**. Even if the Gemini API is unavailable or the free-tier quota is hit, the agent will gracefully switch to its internal **extractive summarization engine**, ensuring the user always receives a valid response.
