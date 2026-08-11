from fastapi import FastAPI
from app.api.health import router as health_router
from app.api.users import router as users_router
from app.api.auth import router as auth_router
from app.api.agent import router as agent_router


app = FastAPI(
    title="Agente IA API",
    version="0.1.0",
)


app.include_router(health_router)
app.include_router(users_router)
app.include_router(auth_router)
app.include_router(agent_router)