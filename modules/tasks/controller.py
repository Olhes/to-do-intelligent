from typing import List, Optional
from modules.tasks.model import Task
from modules.tasks.service import TaskService


class TaskController:
    """Controlador para manejar operaciones de tareas"""
    
    def __init__(self, task_service: TaskService = None):
        self.task_service = task_service or TaskService()
    
    def create(self, task_data: dict) -> dict:
        """Crea una nueva tarea desde datos de entrada"""
        task = Task(
            content=task_data.get('content', ''),
            category=task_data.get('category', 'Otro'),
            priority=task_data.get('priority', 'Media'),
            urgency=task_data.get('urgency', 'Normal'),
            importance=task_data.get('importance', 'Importante'),
            is_reminder=task_data.get('is_reminder', False),
            deadline=task_data.get('deadline')
        )
        
        task_id = self.task_service.create_task(task)
        task.id = task_id
        
        return task.to_dict()
    
    def delete(self, task_id: int) -> dict:
        """Elimina una tarea"""
        success = self.task_service.delete_task(task_id)
        
        return {
            'success': success,
            'message': 'Tarea eliminada' if success else 'No se encontró la tarea'
        }
    
    def get_all(self) -> List[dict]:
        """Obtiene todas las tareas"""
        tasks = self.task_service.get_all_tasks()
        return [task.to_dict() for task in tasks]
    
    def get_by_urgency(self) -> dict:
        """Obtiene tareas separadas por urgencia"""
        urgent_tasks, normal_tasks = self.task_service.get_tasks_by_urgency()
        
        return {
            'urgent': [task.to_dict() for task in urgent_tasks],
            'normal': [task.to_dict() for task in normal_tasks]
        }
    
    def get_by_eisenhower(self) -> dict:
        """Obtiene tareas organizadas por cuadrantes de Eisenhower"""
        quadrants = self.task_service.get_tasks_by_eisenhower()
        
        return {
            'urgent_important': [task.to_dict() for task in quadrants['urgent_important']],
            'important_not_urgent': [task.to_dict() for task in quadrants['important_not_urgent']],
            'urgent_not_important': [task.to_dict() for task in quadrants['urgent_not_important']],
            'neither': [task.to_dict() for task in quadrants['neither']]
        }
    
    def get_reminders(self) -> List[dict]:
        """Obtiene todos los recordatorios"""
        tasks = self.task_service.get_reminders()
        return [task.to_dict() for task in tasks]
    
    def update_quadrant(self, task_id: int, urgency: str, importance: str) -> dict:
        """Actualiza el cuadrante de una tarea"""
        success = self.task_service.update_task_quadrant(task_id, urgency, importance)
        
        return {
            'success': success,
            'message': 'Tarea movida exitosamente' if success else 'No se pudo mover la tarea'
        }
    
    def update_content(self, task_id: int, content: str) -> dict:
        """Actualiza el contenido de una tarea"""
        success = self.task_service.update_task_content(task_id, content)
        
        return {
            'success': success,
            'message': 'Tarea actualizada exitosamente' if success else 'No se pudo actualizar la tarea'
        }
