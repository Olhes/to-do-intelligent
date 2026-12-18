import streamlit as st
from modules.tasks.controller import TaskController


class TaskRoutes:
    """Rutas/endpoints para el módulo de tareas en Streamlit"""
    
    def __init__(self, controller: TaskController = None):
        self.controller = controller or TaskController()
    
    def handle_create(self, task_data: dict):
        """Maneja la creación de una tarea"""
        result = self.controller.create(task_data)
        st.success("✅ Tarea agregada y clasificada!")
        return result
    
    def handle_delete(self, task_id: int):
        """Maneja la eliminación de una tarea"""
        result = self.controller.delete(task_id)
        if result['success']:
            st.success("✅ Tarea eliminada")
        else:
            st.error("❌ No se pudo eliminar la tarea")
        return result
    
    def get_all_tasks(self):
        """Obtiene todas las tareas para display"""
        return self.controller.get_all()
    
    def get_tasks_by_urgency(self):
        """Obtiene tareas separadas por urgencia para display"""
        return self.controller.get_by_urgency()
    
    def get_tasks_by_eisenhower(self):
        """Obtiene tareas organizadas por cuadrantes de Eisenhower"""
        return self.controller.get_by_eisenhower()
    
    def handle_update_quadrant(self, task_id: int, urgency: str, importance: str):
        """Maneja la actualización del cuadrante de una tarea"""
        result = self.controller.update_quadrant(task_id, urgency, importance)
        if result['success']:
            st.success("✅ Tarea movida exitosamente")
        else:
            st.error("❌ No se pudo mover la tarea")
        return result
    
    def handle_update_content(self, task_id: int, content: str):
        """Maneja la actualización del contenido de una tarea"""
        result = self.controller.update_content(task_id, content)
        if result['success']:
            st.success("✅ Tarea actualizada exitosamente")
        else:
            st.error("❌ No se pudo actualizar la tarea")
        return result
    
    def get_reminders(self):
        """Obtiene recordatorios para display"""
        return self.controller.get_reminders()
