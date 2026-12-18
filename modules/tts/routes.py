from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from .service import TTSService
import os

router = APIRouter(prefix="/tts", tags=["TTS"])

class TTSRequest(BaseModel):
    text: str
    voice_file: str = None  # Opcional: archivo de audio para clonar voz

@router.post("/test-voice")
async def test_voice_cloning():
    """Prueba la voz clonada desde static/voice.wav"""
    try:
        import os
        voice_file = "static/voice.wav"
        if os.path.exists(voice_file):
            audio_path = TTSService.generate_audio("Hola Jhon, esta es una prueba con tu voz clonada", voice_file=voice_file)
            filename = os.path.basename(audio_path)
            audio_url = f"/static/audio/{filename}"
            return {"success": True, "audio_url": audio_url, "message": "Voz clonada usada"}
        else:
            return {"success": False, "message": f"Archivo {voice_file} no encontrado"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/reload")
async def reload_tts_model():
    """Recarga el modelo TTS (útil para cambiar de voz)"""
    try:
        from modules.tts.service import TTSService
        TTSService.reload_model()
        return {"success": True, "message": "Modelo TTS recargado"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/generate")
async def generate_audio(request: TTSRequest):
    """
    Genera audio desde texto usando Pocket TTS
    
    Args:
        request: Contiene el texto a convertir a audio
        
    Returns:
        URL del archivo de audio generado
    """
    try:
        audio_path = TTSService.generate_audio(request.text, voice_file=request.voice_file)
        
        # Retornar la ruta relativa para acceder desde el frontend
        filename = os.path.basename(audio_path)
        audio_url = f"/static/audio/{filename}"
        
        return {
            "audio_url": audio_url,
            "filename": filename
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
