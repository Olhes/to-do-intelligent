from modules.assistant.model import SummaryRequest, SummaryResponse
from modules.assistant.service import AssistantService


class AssistantController:
    """Controlador para manejar operaciones del asistente"""
    
    def __init__(self, assistant_service: AssistantService = None):
        self.assistant_service = assistant_service or AssistantService()
    
    def generate_summary(self, request: SummaryRequest) -> dict:
        """Genera un resumen de las tareas"""
        response = self.assistant_service.generate_summary(
            include_audio=request.include_audio
        )
        
        return response.to_dict()
    
    def get_summary_text_only(self) -> dict:
        """Obtiene solo el texto del resumen"""
        response = self.assistant_service.generate_summary(include_audio=False)
        return {'text': response.text}
    
    def get_summary_with_audio(self) -> dict:
        """Obtiene el resumen con audio"""
        response = self.assistant_service.generate_summary(include_audio=True)
        return {
            'text': response.text,
            'audio': response.audio
        }
