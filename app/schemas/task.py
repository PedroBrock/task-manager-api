from pydantic import BaseModel
from app.models.task import Priority, Status

class TaskCreate(BaseModel):
    title: str
    description: str | None = None
    priority: Priority = Priority.medium
    status: Status = Status.pending

class TaskUpdate(BaseModel):
    title: str | None = None
    description: str | None = None
    priority: Priority | None = None
    status: Status | None = None

class TaskOut(BaseModel):
    id: int
    title: str
    description: str | None
    priority: Priority
    status: Status
    owner_id: int

    model_config = {"from_attributes": True}
