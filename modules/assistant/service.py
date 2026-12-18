import cohere
from config.settings import settings
from modules.assistant.model import SummaryResponse
from modules.tasks.service import TaskService
from modules.tts.service import TTSService as PocketTTSService



class AssistantService:
    """Servicio de lógica de negocio para el asistente"""
    
    def __init__(self, task_service: TaskService = None):
        self.task_service = task_service or TaskService()
        self.tts_service = PocketTTSService()
        self.use_cohere = bool(settings.COHERE_API_KEY)
    
    def generate_summary(self, include_audio: bool = False, username: str = "Usuario") -> SummaryResponse:
        """Genera un resumen conversacional de las tareas pendientes"""
        tasks = self.task_service.get_all_tasks()
        
        if not tasks:
            summary_text = f"Señor {username}, no tiene tareas pendientes en este momento."
        elif self.use_cohere:
            summary_text = self._generate_with_cohere(tasks, username)
        else:
            summary_text = self._generate_local(tasks, username)
        
        audio_url = None
        if include_audio:
            try:
                # Usar voz clonada desde static/voice.wav si existe
                import os
                voice_file = "static/voice.wav"
                
                if os.path.exists(voice_file):
                    audio_path = self.tts_service.generate_audio(summary_text, voice_file=voice_file)
                else:
                    audio_path = self.tts_service.generate_audio(summary_text)
                
                # Retornar la URL relativa para acceder desde el frontend
                filename = os.path.basename(audio_path)
                audio_url = f"/static/audio/{filename}"
            except Exception as e:
                print(f"Error generando audio: {e}")
                import traceback
                traceback.print_exc()
        
        return SummaryResponse(text=summary_text, audio=audio_url)
    
    def _generate_with_cohere(self, tasks, username: str = "Usuario") -> str:
        """Genera resumen usando Cohere API con estilo Jarvis"""
        try:
            client = cohere.Client(settings.COHERE_API_KEY)
            
            tasks_text = "\n".join([
                f"- {t.content} (Prioridad: {t.priority}, Urgencia: {t.urgency})" 
                for t in tasks
            ])
            
            prompt = f"""
            Eres Jarvis, un asistente de IA extremadamente formal, educado y conciso. Te diriges al usuario como "{username}".
            
            Tareas actuales:
            {tasks_text}
            
            Genera un resumen breve y directo (máximo 2 oraciones) de las tareas pendientes.
            Sé formal, educado y preciso. No uses emojis ni lenguaje coloquial.
            """
            
            response = client.chat(
                message=prompt,
                model=settings.COHERE_MODEL,
                temperature=0.5
            )
            
            return response.text
            
        except Exception as e:
            print(f"Error con Cohere: {e}. Usando resumen local...")
            return self._generate_local(tasks, username)
    
    def _generate_local(self, tasks, username: str = "Usuario") -> str:
        """Genera resumen local simple con estilo Jarvis"""
        task_count = len(tasks)
        urgent_count = sum(1 for t in tasks if t.urgency == "Urgente")
        
        return f"Señor {username}, tiene {task_count} tareas pendientes, de las cuales {urgent_count} requieren atención inmediata."