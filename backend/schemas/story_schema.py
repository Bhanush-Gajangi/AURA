from pydantic import BaseModel


class StoryRequest(BaseModel):
    prompt: str


class StoryResponse(BaseModel):
    success: bool
    story: str
