from app.agent.providers.openai_provider import OpenAIProvider
from app.agent.schemas import AgentRequest, AgentResponse

provider = OpenAIProvider()


async def process_message(
    request: AgentRequest,
) -> AgentResponse:

    response = await provider.generate(
        request.message
    )

    return AgentResponse(
        response=response
    )