from fastapi import FastAPI
from app.core.config import settings
from app.routers import auth, users, tasks

app = FastAPI(
    title=settings.APP_NAME,
    description="API REST para gerenciamento de tarefas com autenticação JWT.",
    version="1.0.0",
)

app.include_router(auth.router)
app.include_router(users.router)
app.include_router(tasks.router)

@app.get("/", tags=["Health"])
def root():
    return {"status": "ok", "app": settings.APP_NAME}
