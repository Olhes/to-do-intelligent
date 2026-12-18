import os
import json
import re
import cohere
from config.settings import settings
from modules.classification.model import ClassificationResult


class ClassificationService:
    """Servicio de lógica de negocio para clasificación de tareas"""
    
    def __init__(self):
        self.use_cohere = bool(settings.COHERE_API_KEY)
    
    def classify_task(self, task_text: str) -> ClassificationResult:
        """Clasifica una tarea y retorna sus atributos"""
        if self.use_cohere:
            return self._classify_with_cohere(task_text)
        return self._classify_local(task_text)
    
    def _classify_with_cohere(self, task_text: str) -> ClassificationResult:
        """Clasificación usando Cohere API"""
        try:
            client = cohere.Client(settings.COHERE_API_KEY)
            
            prompt = f"""
            Analiza la siguiente tarea y clasifícala de manera estricta:
            
            Tarea: "{task_text}"
            
            REGLAS DE CLASIFICACIÓN:
            
            URGENCIA - "Urgente" SIEMPRE que:
            - Mencione "hoy", "mañana", "ahora", "ya", "inmediato"
            - Tenga plazos específicos: "antes de las X", "para el día X"
            - Use palabras fuertes: "urgente", "necesito", "tengo que"
            - Indique consecuencias negativas: "si no lo hago...", "el jefe se enojará"
            
            URGENCIA - "Normal" cuando:
            - Sea algo general sin fecha específica
            - Use palabras suaves: "quizás", "algún día", "me gustaría"
            - Sea un recordatorio simple
            
            IMPORTANCIA - "Importante" cuando:
            - Afecte objetivos de largo plazo (estudio, carrera, salud)
            - Tenga impacto significativo en tu vida
            - Sea relacionado con trabajo, finanzas o salud
            - Use palabras como "meta", "objetivo", "importante", "crítico"
            
            IMPORTANCIA - "No Importante" cuando:
            - Sea trivial o opcional
            - No tenga consecuencias significativas
            - Sea entretenimiento o actividades de tiempo libre
            - Use palabras como "divertirse", "pasar tiempo", "opcional"
            
            PRIORIDAD - "Alta" cuando sea urgente + importante
            PRIORIDAD - "Media" cuando tenga fecha pero no crítico
            PRIORIDAD - "Baja" cuando sea algo opcional
            
            CATEGORÍA: Trabajo/Casa/Compras/Salud/Finanzas/Otro
            RECORDATORIO: true si empieza con "recordar", "recordatorio", "no olvidar"
            
            Responde SOLO con un JSON con este formato:
            {{
                "category": "Trabajo/Casa/Compras/Salud/Finanzas/Otro",
                "priority": "Alta/Media/Baja",
                "urgency": "Urgente/Normal",
                "importance": "Importante/No Importante",
                "is_reminder": true/false,
                "deadline": "fecha si se menciona, null si no"
            }}
            
            Sé estricto: si hay cualquier indicio de urgencia, clasifícalo como "Urgente".
            """
            
            response = client.chat(
                message=prompt,
                model=settings.COHERE_MODEL,
                temperature=0.1
            )
            
            response_text = response.text
            json_match = re.search(r'\{[^{}]*\}', response_text)
            
            if json_match:
                result = json.loads(json_match.group())
                return ClassificationResult.from_dict(result)
            
            raise Exception("No se pudo extraer JSON de la respuesta de Cohere")
            
        except Exception as e:
            print(f"Error con Cohere: {e}. Usando sistema local...")
            return self._classify_local(task_text)
    
    def _classify_local(self, task_text: str) -> ClassificationResult:
        """Clasificación local usando reglas básicas"""
        task_lower = task_text.lower()
        
        # Palabras de urgencia
        urgent_keywords = ['hoy', 'mañana', 'ahora', 'ya', 'inmediato', 'urgente', 'antes de', 
                          'tengo que', 'necesito', 'para el', 'deadline', 'plazo']
        
        # Palabras de recordatorio
        reminder_keywords = ['recordar', 'recordatorio', 'no olvidar', 'acordarse']
        
        # Palabras de importancia
        important_keywords = ['meta', 'objetivo', 'importante', 'crítico', 'estudio', 'carrera', 
                            'salud', 'trabajo', 'finanzas', 'proyecto', 'examen']
        
        # Palabras de no importancia
        not_important_keywords = ['divertirse', 'pasar tiempo', 'opcional', 'entretenimiento', 
                                'juego', 'película', 'series', 'ocio']
        
        # Categorías
        categories = {
            'trabajo': ['trabajo', 'oficina', 'jefe', 'reunión', 'reporte', 'proyecto', 'cliente'],
            'casa': ['casa', 'limpiar', 'cocinar', 'lavar', 'ordenar', 'habitación'],
            'compras': ['comprar', 'supermercado', 'tienda', 'mercado', 'compras'],
            'salud': ['salud', 'médico', 'cita', 'medicina', 'ejercicio', 'gimnasio'],
            'finanzas': ['pagar', 'factura', 'dinero', 'banco', 'cuenta', 'impuesto']
        }
        
        # Detectar urgencia
        is_urgent = any(keyword in task_lower for keyword in urgent_keywords)
        
        # Detectar recordatorio
        is_reminder = any(keyword in task_lower for keyword in reminder_keywords)
        
        # Detectar importancia
        is_important = any(keyword in task_lower for keyword in important_keywords)
        is_not_important = any(keyword in task_lower for keyword in not_important_keywords)
        
        if is_not_important:
            importance = "No Importante"
        elif is_important:
            importance = "Importante"
        else:
            importance = "Importante"  # Default a importante
        
        # Detectar categoría
        category = "Otro"
        for cat, keywords in categories.items():
            if any(keyword in task_lower for keyword in keywords):
                category = cat.capitalize()
                break
        
        # Determinar prioridad
        if is_urgent and is_important:
            priority = "Alta"
        elif is_urgent:
            priority = "Media"
        elif any(word in task_lower for word in ['me gustaría', 'quizás', 'algún día']):
            priority = "Baja"
        else:
            priority = "Media"
        
        # Urgencia
        urgency = "Urgente" if is_urgent else "Normal"
        
        return ClassificationResult(
            category=category,
            priority=priority,
            urgency=urgency,
            importance=importance,
            is_reminder=is_reminder,
            deadline=None
        )
