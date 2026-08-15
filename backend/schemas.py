from pydantic import BaseModel, Field, field_validator
from typing import Optional, List

class TaskBase(BaseModel):
    title: str = Field(..., min_length=1)
    priority: str = Field(default="medium", pattern="^(low|medium|high)$")
    due_date: Optional[str] = None
    
    @field_validator('title')
    def title_must_not_be_blank(cls, v):
        if not v.strip():
            raise ValueError("Title cannot be empty whitespace")
        return v.strip()

class TaskCreate(TaskBase):
    project_id: int

class TaskResponse(TaskBase):
    id: int
    project_id: int
    class Config:
        from_attributes = True

class ProjectCreate(BaseModel):
    title: str
    owner_id: int

class ProjectResponse(BaseModel):
    id: int
    title: str
    owner_id: int
    tasks: List[TaskResponse] = []
    class Config:
        from_attributes = True

class UserCreate(BaseModel):
    email: str

class UserResponse(BaseModel):
    id: int
    email: str
    class Config:
        from_attributes = True
        
class QuickAddTaskRequest(BaseModel):
    description: str
    project_id:  int