from openai import AsyncOpenAI

from app.core.config import settings


class OpenAIProvider:
    def __init__(self):
        self.client = AsyncOpenAI(
            api_key=settings.openai_api_key,
        )

    async def generate(self, message: str) -> str:
        response = await self.client.responses.create(
            model=settings.openai_model,
            input=message,
        )

        return response.output_text