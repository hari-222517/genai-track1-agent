from fastapi import FastAPI, HTTPException
from app.schemas import SummarizeRequest, SummarizeResponse
from app.agent import run_summarizer_agent

app = FastAPI(
    title="Smart Text Summarizer Agent",
    description="A clean, single-task AI agent for text summarization built for Gen AI Track 1.",
    version="1.0.0"
)

@app.get("/")
def root():
    return {
        "project": "Smart Text Summarizer Agent",
        "status": "online",
        "docs": "/docs"
    }

@app.get("/health")
def health_check():
    return {"status": "healthy"}

@app.post("/summarize", response_model=SummarizeResponse)
def summarize_text(request: SummarizeRequest):
    try:
        summary, key_points = run_summarizer_agent(request.text, request.mode)
        return SummarizeResponse(
            summary=summary,
            key_points=key_points,
            mode=request.mode
        )
    except Exception as e:
        # This catch-all is safety; the agent should handle most errors internally
        raise HTTPException(status_code=500, detail=f"Internal Server Error: {str(e)}")
