from sqlalchemy.orm import Session
from fastapi import HTTPException, status
from app.models.task import Task, Priority, Status
from app.schemas.task import TaskCreate, TaskUpdate

def create_task(db: Session, task_data: TaskCreate, owner_id: int) -> Task:
    task = Task(**task_data.model_dump(), owner_id=owner_id)
    db.add(task)
    db.commit()
    db.refresh(task)
    return task

def get_tasks(
    db: Session,
    owner_id: int,
    status: Status | None = None,
    priority: Priority | None = None,
) -> list[Task]:
    query = db.query(Task).filter(Task.owner_id == owner_id)
    if status:
        query = query.filter(Task.status == status)
    if priority:
        query = query.filter(Task.priority == priority)
    return query.all()

def get_task_or_404(db: Session, task_id: int, owner_id: int) -> Task:
    task = db.query(Task).filter(Task.id == task_id, Task.owner_id == owner_id).first()
    if not task:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Tarefa não encontrada")
    return task

def update_task(db: Session, task_id: int, task_data: TaskUpdate, owner_id: int) -> Task:
    task = get_task_or_404(db, task_id, owner_id)
    for field, value in task_data.model_dump(exclude_unset=True).items():
        setattr(task, field, value)
    db.commit()
    db.refresh(task)
    return task

def delete_task(db: Session, task_id: int, owner_id: int) -> None:
    task = get_task_or_404(db, task_id, owner_id)
    db.delete(task)
    db.commit()
