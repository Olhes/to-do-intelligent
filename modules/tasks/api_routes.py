from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from modules.tasks.service import TaskService
from modules.tasks.model import Task
from modules.classification.service import ClassificationService
from modules.tts.service import TTSService
from typing import Optional

router = APIRouter(prefix="/tasks", tags=["Tasks"])


class TaskCreateRequest(BaseModel):
    content: str
    include_audio: bool = False


class TaskResponse(BaseModel):
    id: int
    content: str
    category: str
    priority: str
    urgency: str
    importance: str
    is_reminder: bool
    audio_url: Optional[str] = None


@router.post("/create", response_model=TaskResponse)
async def create_task(request: TaskCreateRequest):
    """
    Crea una nueva tarea con clasificación automática y opcionalmente genera audio
    
    Args:
        request: Contenido de la tarea y si se debe incluir audio
        
    Returns:
        Tarea creada con sus atributos y opcionalmente URL de audio
    """
    try:
        # Clasificar la tarea
        classification_service = ClassificationService()
        classification = classification_service.classify_task(request.content)
        
        # Crear la tarea
        task_service = TaskService()
        task = Task(
            content=request.content,
            category=classification.category,
            priority=classification.priority,
            urgency=classification.urgency,
            importance=classification.importance,
            is_reminder=classification.is_reminder,
            deadline=classification.deadline
        )
        
        task_id = task_service.create_task(task)
        
        # Generar audio si se solicita
        audio_url = None
        if request.include_audio:
            try:
                tts_service = TTSService()
                audio_path = tts_service.generate_audio(request.content)
                import os
                filename = os.path.basename(audio_path)
                audio_url = f"/static/audio/{filename}"
            except Exception as e:
                print(f"Error generando audio: {e}")
        
        return TaskResponse(
            id=task_id,
            content=task.content,
            category=task.category,
            priority=task.priority,
            urgency=task.urgency,
            importance=task.importance,
            is_reminder=task.is_reminder,
            audio_url=audio_url
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/all")
async def get_all_tasks():
    """Obtiene todas las tareas"""
    try:
        task_service = TaskService()
        tasks = task_service.get_all_tasks()
        return {"tasks": tasks}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.delete("/{task_id}")
async def delete_task(task_id: int):
    """Elimina una tarea por ID"""
    try:
        task_service = TaskService()
        success = task_service.delete_task(task_id)
        return {"success": success}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.put("/{task_id}")
async def update_task(task_id: int, urgency: str, importance: str):
    """Actualiza la urgencia e importancia de una tarea (mover entre cuadrantes)"""
    try:
        task_service = TaskService()
        success = task_service.update_task_quadrant(task_id, urgency, importance)
        
        if not success:
            raise HTTPException(status_code=404, detail="Task not found")
        
        return {"success": success}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
