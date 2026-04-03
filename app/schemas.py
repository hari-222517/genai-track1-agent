from pydantic import BaseModel, Field
from typing import List, Optional

class SummarizeRequest(BaseModel):
    text: str = Field(..., description="The input text to be summarized")
    mode: str = Field("short", description="Summary mode: short, medium, or detailed")

class SummarizeResponse(BaseModel):
    summary: str = Field(..., description="The generated summary")
    key_points: List[str] = Field(default_factory=list, description="Key points extracted from the text")
    mode: str = Field(..., description="The summary mode used")
