import streamlit as st
from modules.classification.controller import ClassificationController


class ClassificationRoutes:
    """Rutas/endpoints para el módulo de clasificación en Streamlit"""
    
    def __init__(self, controller: ClassificationController = None):
        self.controller = controller or ClassificationController()
    
    def handle_classify(self, task_text: str) -> dict:
        """Maneja la clasificación de una tarea"""
        with st.spinner("Analizando tu tarea..."):
            result = self.controller.classify(task_text)
            return result
    
    def render_classification_input(self, on_classify_callback):
        """Renderiza el formulario de entrada para clasificación"""
        st.markdown("### ✨ Nueva Tarea")
        
        task_input = st.text_area(
            "Escribe tu tarea...",
            placeholder="Ej: Tengo que terminar el reporte antes de las 5pm...",
            height=100
        )
        
        if st.button("🌟 Analizar y Agregar", type="primary"):
            if task_input:
                classification = self.handle_classify(task_input)
                on_classify_callback(task_input, classification)
            else:
                st.warning("Por favor escribe una tarea")
