from dataclasses import dataclass
from datetime import datetime
from typing import Optional
from sqlalchemy import Column, Integer, String, DateTime
from sqlalchemy.ext.declarative import declarative_base

Base = declarative_base()

@dataclass
class Task:
    """Modelo de datos para una tarea"""
    id: Optional[int] = None
    content: str = ""
    category: str = "Otro"
    priority: str = "Media"
    urgency: str = "Normal"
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
            'is_reminder': self.is_reminder,
            'created_at': self.created_at,
            'deadline': self.deadline
        }
    
    @classmethod
    def from_dict(cls, data: dict) -> 'Task':
        """Crea una instancia desde un diccionario"""
        return cls(**data)


class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String(50), unique=True, nullable=False, index=True)
    email = Column(String(100), unique=True, nullable=False, index=True)
    name = Column(String(100))
    provider = Column(String(20), default='credentials')
    provider_id = Column(String(100))
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    