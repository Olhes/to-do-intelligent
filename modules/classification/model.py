from dataclasses import dataclass
from typing import Optional


@dataclass
class ClassificationRequest:
    """Modelo para solicitud de clasificación"""
    task_text: str
    
    def to_dict(self) -> dict:
        return {'task_text': self.task_text}
    
    @classmethod
    def from_dict(cls, data: dict) -> 'ClassificationRequest':
        return cls(task_text=data.get('task_text', ''))


@dataclass
class ClassificationResult:
    """Modelo para resultado de clasificación"""
    category: str
    priority: str
    urgency: str
    importance: str = "Importante"  # Nuevo campo para matriz de Eisenhower
    is_reminder: bool = False
    deadline: Optional[str] = None
    
    def to_dict(self) -> dict:
        return {
            'category': self.category,
            'priority': self.priority,
            'urgency': self.urgency,
            'importance': self.importance,
            'is_reminder': self.is_reminder,
            'deadline': self.deadline
        }
    
    @classmethod
    def from_dict(cls, data: dict) -> 'ClassificationResult':
        return cls(
            category=data.get('category', 'Otro'),
            priority=data.get('priority', 'Media'),
            urgency=data.get('urgency', 'Normal'),
            importance=data.get('importance', 'Importante'),
            is_reminder=data.get('is_reminder', False),
            deadline=data.get('deadline')
        )
