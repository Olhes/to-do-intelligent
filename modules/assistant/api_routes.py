from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from modules.assistant.service import AssistantService
from modules.assistant.model import SummaryRequest

router = APIRouter(prefix="/assistant", tags=["Assistant"])


class SummaryAPIRequest(BaseModel):
    include_audio: bool = False
    username: str = "Usuario"


@router.post("/summary")
async def generate_summary(request: SummaryAPIRequest):
    """
    Genera un resumen conversacional de las tareas pendientes
    
    Args:
        request: Contiene si se debe incluir audio y el nombre del usuario
        
    Returns:
        Resumen de tareas con texto y opcionalmente URL de audio
    """
    try:
        service = AssistantService()
        response = service.generate_summary(include_audio=request.include_audio, username=request.username)
        
        return {
            "text": response.text,
            "audio_url": response.audio,
            "has_audio": response.audio is not None
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
