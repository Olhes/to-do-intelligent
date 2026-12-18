from dataclasses import dataclass
from datetime import datetime
from typing import Optional


@dataclass
class Task:
    """Modelo de datos para una tarea"""
    id: Optional[int] = None
    content: str = ""
    category: str = "Otro"
    priority: str = "Media"
    urgency: str = "Normal"
    importance: str = "Importante"  # Nuevo campo para matriz de Eisenhower
    is_reminder: bool = False
    created_at: Optional[datetime] = None
    deadline: Optional[datetime] = None
    
    def to_dict(self) -> dict:
        """Convierte el modelo a diccionario"""
        return {
            'id': self.id,
            'content': self.content,
            'category': self.category,
            'priority': self.priority,
            'urgency': self.urgency,
            'importance': self.importance,
            'is_reminder': self.is_reminder,
            'created_at': self.created_at,
            'deadline': self.deadline
        }
    
    @classmethod
    def from_dict(cls, data: dict) -> 'Task':
        """Crea una instancia desde un diccionario"""
        return cls(**data)
    
    def get_eisenhower_quadrant(self) -> str:
        """Determina en qué cuadrante de Eisenhower está la tarea"""
        if self.urgency == "Urgente" and self.importance == "Importante":
            return "urgent_important"  # Rojo Cereza
        elif self.urgency == "Normal" and self.importance == "Importante":
            return "important_not_urgent"  # Azul Cobalto
        elif self.urgency == "Urgente" and self.importance == "No Importante":
            return "urgent_not_important"  # Verde Esmeralda
        else:
            return "neither"  # Amarillo Canario
