from fastapi import APIRouter, HTTPException, Depends, status, Request
from app.models import TaskCreate, Task
from app.storage import TaskStore


router = APIRouter(prefix="/tasks", tags=["tasks"])

def get_task_store(request: Request) -> TaskStore:
    return request.app.state.task_store

@router.post("/", response_model=Task, status_code=status.HTTP_201_CREATED)
def create_task(
    task_data: TaskCreate,
    store: TaskStore = Depends(get_task_store)
):
    new_task = Task(
        id=0,
        title=task_data.title,
        description=task_data.description,
        status=task_data.status
    )
    return store.add_task(new_task)

@router.get("/", response_model=list[Task])
def get_all_tasks(store: TaskStore = Depends(get_task_store)):
    return store.get_all_tasks()

@router.get("/{task_id}", response_model=Task)
def get_task(task_id: int, store: TaskStore = Depends(get_task_store)):
    task = store.get_task_by_id(task_id)
    if task is None:
        raise HTTPException(status_code=404, detail="Задача не найдена")
    return task