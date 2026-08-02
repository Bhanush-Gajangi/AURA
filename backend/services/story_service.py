class StoryService:
    async def generate_story(self, prompt: str) -> str:
        return f"This is a dummy story generated for: {prompt}"
