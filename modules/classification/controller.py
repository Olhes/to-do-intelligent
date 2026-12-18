from modules.classification.model import ClassificationRequest, ClassificationResult
from modules.classification.service import ClassificationService


class ClassificationController:
    """Controlador para manejar operaciones de clasificación"""
    
    def __init__(self, classification_service: ClassificationService = None):
        self.classification_service = classification_service or ClassificationService()
    
    def classify(self, task_text: str) -> dict:
        """Clasifica una tarea desde texto"""
        result = self.classification_service.classify_task(task_text)
        return result.to_dict()
    
    def classify_from_request(self, request: ClassificationRequest) -> dict:
        """Clasifica una tarea desde un objeto de solicitud"""
        result = self.classification_service.classify_task(request.task_text)
        return result.to_dict()
