from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime

class ChatRequest(BaseModel):
    message: str
    session_id: str

class ChatResponse(BaseModel):
    response: str
    session_id: str

class FileInfo(BaseModel):
    id: str
    filename: str
    path: str
    upload_time: datetime

class ResearchTask(BaseModel):
    topic: str
    task_type: str  # "information_retrieval", "literature_summary", etc.
    parameters: Optional[dict] = {}