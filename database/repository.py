from typing import List, Optional
from database.models import Task
from database.connection import DatabaseConnection


class TaskRepository:
    """Repositorio para operaciones CRUD de tareas"""
    
    def __init__(self, db_connection: DatabaseConnection = None):
        self.db = db_connection or DatabaseConnection()
    
    def save(self, task: Task) -> int:
        """Guarda una tarea y retorna su ID"""
        conn = self.db.get_connection()
        cursor = conn.cursor()
        
        cursor.execute('''
            INSERT INTO tasks (content, category, priority, urgency, is_reminder, deadline)
            VALUES (?, ?, ?, ?, ?, ?)
        ''', (
            task.content,
            task.category,
            task.priority,
            task.urgency,
            task.is_reminder,
            task.deadline
        ))
        
        task_id = cursor.lastrowid
        conn.commit()
        conn.close()
        
        return task_id
    
    def delete(self, task_id: int) -> bool:
        """Elimina una tarea por su ID"""
        conn = self.db.get_connection()
        cursor = conn.cursor()
        
        cursor.execute('DELETE FROM tasks WHERE id = ?', (task_id,))
        
        affected_rows = cursor.rowcount
        conn.commit()
        conn.close()
        
        return affected_rows > 0
    
    def get_all(self) -> List[Task]:
        """Obtiene todas las tareas"""
        conn = self.db.get_connection()
        cursor = conn.cursor()
        
        cursor.execute('SELECT * FROM tasks ORDER BY created_at DESC')
        rows = cursor.fetchall()
        
        conn.close()
        
        return [self._row_to_task(row) for row in rows]
    
    def get_by_urgency(self) -> tuple[List[Task], List[Task]]:
        """Obtiene tareas separadas por urgencia"""
        conn = self.db.get_connection()
        cursor = conn.cursor()
        
        urgent_rows = cursor.execute(
            'SELECT * FROM tasks WHERE urgency = "Urgente" ORDER BY created_at DESC'
        ).fetchall()
        
        normal_rows = cursor.execute(
            'SELECT * FROM tasks WHERE urgency = "Normal" ORDER BY created_at DESC'
        ).fetchall()
        
        conn.close()
        
        urgent_tasks = [self._row_to_task(row) for row in urgent_rows]
        normal_tasks = [self._row_to_task(row) for row in normal_rows]
        
        return urgent_tasks, normal_tasks
    
    def get_reminders(self) -> List[Task]:
        """Obtiene todas las tareas que son recordatorios"""
        conn = self.db.get_connection()
        cursor = conn.cursor()
        
        cursor.execute('SELECT * FROM tasks WHERE is_reminder = 1')
        rows = cursor.fetchall()
        
        conn.close()
        
        return [self._row_to_task(row) for row in rows]
    
    def _row_to_task(self, row: tuple) -> Task:
        """Convierte una fila de la base de datos a un objeto Task"""
        return Task(
            id=row[0],
            content=row[1],
            category=row[2],
            priority=row[3],
            urgency=row[4],
            is_reminder=bool(row[5]),
            created_at=row[6],
            deadline=row[7]
        )
