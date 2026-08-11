from app.agent.schemas import AgentRequest, AgentResponse


def process_message(request: AgentRequest) -> AgentResponse:
    return AgentResponse(
        response=f"Recibí tu mensaje: {request.message}"
    )