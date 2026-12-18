from typing import List, Optional
from modules.tasks.model import Task
from database.connection import DatabaseConnection
from config.settings import settings


class TaskService:
    """Servicio de lógica de negocio para tareas"""
    
    def __init__(self, db_connection: DatabaseConnection = None, user_id: int = None):
        self.db = db_connection or DatabaseConnection()
        self.db_type = settings.DB_TYPE
        self.user_id = user_id  # Para PostgreSQL con multi-usuario
    
    def _get_placeholder(self):
        """Retorna el placeholder correcto según el tipo de base de datos"""
        return '%s' if self.db_type == 'postgresql' else '?'
    
    def create_task(self, task: Task) -> int:
        """Crea una nueva tarea y retorna su ID"""
        conn = self.db.get_connection()
        cursor = conn.cursor()
        
        placeholder = self._get_placeholder()
        
        if self.db_type == 'postgresql':
            cursor.execute(f'''
                INSERT INTO tasks (content, category, priority, urgency, importance, is_reminder, deadline)
                VALUES ({placeholder}, {placeholder}, {placeholder}, {placeholder}, {placeholder}, {placeholder}, {placeholder})
                RETURNING id
            ''', (
                task.content,
                task.category,
                task.priority,
                task.urgency,
                task.importance,
                task.is_reminder,
                task.deadline
            ))
            task_id = cursor.fetchone()[0]
        else:
            cursor.execute(f'''
                INSERT INTO tasks (content, category, priority, urgency, importance, is_reminder, deadline)
                VALUES ({placeholder}, {placeholder}, {placeholder}, {placeholder}, {placeholder}, {placeholder}, {placeholder})
            ''', (
                task.content,
                task.category,
                task.priority,
                task.urgency,
                task.importance,
                task.is_reminder,
                task.deadline
            ))
            task_id = cursor.lastrowid
        
        conn.commit()
        conn.close()
        
        return task_id
    
    def delete_task(self, task_id: int) -> bool:
        """Elimina una tarea por su ID"""
        conn = self.db.get_connection()
        cursor = conn.cursor()
        
        placeholder = self._get_placeholder()
        cursor.execute(f'DELETE FROM tasks WHERE id = {placeholder}', (task_id,))
        
        affected_rows = cursor.rowcount
        conn.commit()
        conn.close()
        
        return affected_rows > 0
    
    def get_all_tasks(self) -> List[Task]:
        """Obtiene todas las tareas"""
        conn = self.db.get_connection()
        cursor = conn.cursor()
        
        cursor.execute('SELECT * FROM tasks ORDER BY created_at DESC')
        rows = cursor.fetchall()
        
        conn.close()
        
        return [self._row_to_task(row) for row in rows]
    
    def get_tasks_by_urgency(self) -> tuple[List[Task], List[Task]]:
        """Obtiene tareas separadas por urgencia"""
        conn = self.db.get_connection()
        cursor = conn.cursor()
        
        placeholder = self._get_placeholder()
        
        urgent_rows = cursor.execute(
            f'SELECT * FROM tasks WHERE urgency = {placeholder} ORDER BY created_at DESC',
            ('Urgente',)
        ).fetchall()
        
        normal_rows = cursor.execute(
            f'SELECT * FROM tasks WHERE urgency = {placeholder} ORDER BY created_at DESC',
            ('Normal',)
        ).fetchall()
        
        conn.close()
        
        urgent_tasks = [self._row_to_task(row) for row in urgent_rows]
        normal_tasks = [self._row_to_task(row) for row in normal_rows]
        
        return urgent_tasks, normal_tasks
    
    def get_tasks_by_eisenhower(self) -> dict:
        """Obtiene tareas organizadas por cuadrantes de Eisenhower"""
        all_tasks = self.get_all_tasks()
        
        quadrants = {
            'urgent_important': [],      # Rojo Cereza
            'important_not_urgent': [],  # Azul Cobalto
            'urgent_not_important': [],  # Verde Esmeralda
            'neither': []               # Amarillo Canario
        }
        
        for task in all_tasks:
            quadrant = task.get_eisenhower_quadrant()
            quadrants[quadrant].append(task)
        
        return quadrants
    
    def get_reminders(self) -> List[Task]:
        """Obtiene todas las tareas que son recordatorios"""
        conn = self.db.get_connection()
        cursor = conn.cursor()
        
        placeholder = self._get_placeholder()
        cursor.execute(f'SELECT * FROM tasks WHERE is_reminder = {placeholder}', (True,))
        rows = cursor.fetchall()
        
        conn.close()
        
        return [self._row_to_task(row) for row in rows]
    
    def update_task_quadrant(self, task_id: int, urgency: str, importance: str) -> bool:
        """Actualiza la urgencia e importancia de una tarea"""
        conn = self.db.get_connection()
        cursor = conn.cursor()
        
        placeholder = self._get_placeholder()
        cursor.execute(
            f'UPDATE tasks SET urgency = {placeholder}, importance = {placeholder} WHERE id = {placeholder}',
            (urgency, importance, task_id)
        )
        
        affected_rows = cursor.rowcount
        conn.commit()
        conn.close()
        
        return affected_rows > 0
    
    def update_task_content(self, task_id: int, content: str) -> bool:
        """Actualiza el contenido de una tarea"""
        conn = self.db.get_connection()
        cursor = conn.cursor()
        
        placeholder = self._get_placeholder()
        cursor.execute(
            f'UPDATE tasks SET content = {placeholder} WHERE id = {placeholder}',
            (content, task_id)
        )
        
        affected_rows = cursor.rowcount
        conn.commit()
        conn.close()
        
        return affected_rows > 0
    
    def _row_to_task(self, row: tuple) -> Task:
        """Convierte una fila de la base de datos a un objeto Task"""
        return Task(
            id=row[0],
            content=row[1],
            category=row[2],
            priority=row[3],
            urgency=row[4],
            importance=row[5] if len(row) > 5 else 'Importante',
            is_reminder=bool(row[6] if len(row) > 6 else row[5]),
            created_at=row[7] if len(row) > 7 else row[6],
            deadline=row[8] if len(row) > 8 else row[7]
        )
