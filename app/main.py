from contextlib import asynccontextmanager
from fastapi import FastAPI
from app.storage import TaskStore
from app.routers.tasks import router as tasks_router

@asynccontextmanager
async def lifespan(application: FastAPI):
    application.state.task_store = TaskStore()
    yield

app = FastAPI(title="Task API", lifespan=lifespan)
app.include_router(tasks_router)