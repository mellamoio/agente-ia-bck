from fastapi import APIRouter, Depends

from app.agent.schemas import AgentRequest, AgentResponse
from app.agent.service import process_message
from app.core.auth import get_current_user
from app.models.user import User


router = APIRouter(
    prefix="/agent",
    tags=["agent"],
)


@router.post(
    "/chat",
    response_model=AgentResponse,
)
async def chat(
    request: AgentRequest,
    current_user: User = Depends(get_current_user),
):
    return await process_message(request)