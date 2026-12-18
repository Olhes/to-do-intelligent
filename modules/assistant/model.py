from dataclasses import dataclass
from typing import Optional


@dataclass
class SummaryRequest:
    """Modelo para solicitud de resumen"""
    include_audio: bool = False
    
    def to_dict(self) -> dict:
        return {'include_audio': self.include_audio}
    
    @classmethod
    def from_dict(cls, data: dict) -> 'SummaryRequest':
        return cls(include_audio=data.get('include_audio', False))


@dataclass
class SummaryResponse:
    """Modelo para respuesta de resumen"""
    text: str
    audio: Optional[str] = None  # URL del archivo de audio
    
    def to_dict(self) -> dict:
        return {
            'text': self.text,
            'audio_url': self.audio,
            'has_audio': self.audio is not None
        }
