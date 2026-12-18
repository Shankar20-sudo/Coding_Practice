from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import os

app = FastAPI(title="NeuralLab API", version="0.2.0")
origins = os.getenv("CORS_ORIGINS", "http://localhost:5500,http://127.0.0.1:5500").split(",")
app.add_middleware(CORSMiddleware, allow_origins=origins, allow_credentials=True,
                   allow_methods=["GET", "POST"], allow_headers=["*"])

class MentorRequest(BaseModel):
    question: str
    challenge: str = ""
    code: str = ""

@app.get("/api/health")
def health():
    return {"status": "ok", "service": "neurallab-api"}

@app.post("/api/mentor")
def mentor(req: MentorRequest):
    # Provider integration intentionally left as a server-side configuration step.
    if not os.getenv("LLM_API_KEY"):
        return {"answer": "AI mentor is not configured yet. For now, break the problem into input, transformation, edge cases and output. " + req.question[:300]}
    return {"answer": "An LLM_API_KEY is present, but no provider adapter has been installed yet."}
