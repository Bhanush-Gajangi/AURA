from fastapi import APIRouter

from backend.schemas.story_schema import StoryRequest, StoryResponse
from backend.services.story_service import StoryService

router = APIRouter(prefix="/story", tags=["Story"])
service = StoryService()


@router.post("/generate", response_model=StoryResponse)
async def generate_story(request: StoryRequest) -> StoryResponse:
    story = await service.generate_story(request.prompt)
    return StoryResponse(success=True, story=story)
